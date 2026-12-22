import os 
import sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,ROOT)
from flask import Flask,jsonify,render_template,request
from main import seed_demo_data
from models.payment import get_payment
from service.booking_system import BookingSystem
from utils.exceptions import  (InvalidInputError,SeatAlreadyBookedError,DataFileError,NotFoundError)

app=Flask(__name__)

system=BookingSystem(os.environ.get("BUS_DATA_DIR",os.path.join(ROOT,"Data")))
seed_demo_data(system)

def bus_json(bus):
    r=bus.route
    return {"bus_id": bus.bus_id, "type": "VIP" if bus.bus_type == "VIP" else "Standard",
            "plate": bus.plate, "departure": bus.departure, "price": bus.calculate_price(),
            "route": {"route_id": r.route_id, "origin": r.origin, "destination": r.destination,
                      "distance_km": r.distance_km, "base_price": r.base_price},
            "total_seats": len(bus.seats), "free_seats": len(bus.available_seats())}

def ticket_json(t):
    p=system.passengers.get(t.passenger_id)
    return {**t.to_dict(),"passenger_name":p.name if p else None}

def body():
    return request.get_json(silent=True) or {}

@app.errorhandler(SeatAlreadyBookedError)
def seat_taken(e):return jsonify(error=str(e)),409
@app.errorhandler(NotFoundError)
def not_found(e):return jsonify(error=str(e)),404
@app.errorhandler(InvalidInputError)
def bad_input(e):return jsonify(error=str(e)),400
@app.errorhandler(ValueError)
def bed_value(e):
    msg=str(e)
    return jsonify(error=msg if msg.startswith("Payment") else "Print enter a valid numbers."),400

@app.errorhandler(KeyError)
def missing_field(e):return jsonify(error=f"Missing field:{e.args[0]}"),400
@app.errorhandler(DataFileError)
def bad_file(e):return jsonify(error=str(e)),500


@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/buses")
def list_buses():
    buses=system.sorted_buses(request.args.get("sort","price"))
    q=request.args.get("q","").strip().lower()
    if q:
        buses=[b for b in buses if q in b.route.destination.lower()]
    return jsonify([bus_json(b) for b in buses])

@app.get("/api/buses/<bus_id>/seats")
def bus_seats(bus_id):
    bus=system.get_bus(bus_id)
    return jsonify(bus=bus_json(bus),seats=[{"number":s.number,"booked":s.is_booked} for s in bus.seats])

@app.post("/api/buses")
def add_bus():
    d = body()
    return jsonify(bus_json(system.add_bus(d["type"], d["plate"], d["route_id"], d["departure"]))), 201

@app.get("/api/routes")
def list_routes():
    return jsonify([r.to_dict() for r in system.routes.values()])

@app.post("/api/routes")
def add_route():
    d = body()
    r = system.add_route(d["origin"], d["destination"], float(d["distance_km"]), float(d["base_price"]))
    return jsonify(r.to_dict()), 201

@app.get("/api/passengers")
def list_passengers():
    return jsonify([p.to_dict() | {"active_tickets": sum(t.is_active for t in system.tickets_of(p.passenger_id))}
                    for p in system.passengers.values()])

@app.post("/api/passengers")
def add_passenger():
    d = body()
    return jsonify(system.register_passenger(d["name"], d["phone"]).to_dict()), 201

@app.get("/api/tickets")
def list_tickets():
    return jsonify([ticket_json(t) for t in reversed(list(system.tickets.values()))])

@app.post("/api/book")
def book():
    d = body()
    method = get_payment(d.get("payment", "cash"))     # check the payment first, so a typo books nothing
    ticket = system.book_ticket(d["passenger_id"], d["bus_id"], int(d["seat_number"]))
    return jsonify(ticket=ticket_json(ticket), receipt=method.receipt(ticket.price), total=method.total(ticket.price)), 201

@app.post("/api/tickets/<ticket_id>/cancel")
def cancel(ticket_id):
    return jsonify(ticket_json(system.cancel_ticket(ticket_id)))

@app.get("/api/stats")
def stats():
    active = [t for t in system.tickets.values() if t.is_active]
    capacity = sum(len(b.seats) for b in system.buses.values())
    by_route = {}
    for t in active:
        dest = system.buses[t.bus_id].route.destination
        by_route[dest] = by_route.get(dest, 0) + t.price
    return jsonify(revenue=sum(t.price for t in active), tickets_sold=len(active),
                   tickets_cancelled=len(system.tickets) - len(active),
                   occupancy_percent=round(100 * len(active) / capacity) if capacity else 0,
                   passengers=len(system.passengers), buses=len(system.buses),
                   revenue_by_destination=by_route)

if __name__ == "__main__":
    app.run(debug=True)