from models.bus import StandardBus, VIPBus
from models.passenger import Passenger
from models.route import Route
from models.ticket import Ticket
from service.algorithm import bubble_sort,binary_search
from service.file_manager import FileManager
from utils.exceptions import InvalidInputError,NotFoundError

TICKET_FIELDS=["ticket_id","passenger_id","bus_id","seat_number","price","status","booked_at"]

class BookingSystem:
    BUS_TYPES={
        "standard": StandardBus,
        "standardbus": StandardBus,
        "vip": VIPBus,
        "vipbus": VIPBus,
    }

    def __init__(self,data_dir="Data"):
        self.files=FileManager(data_dir)
        self.routes={}
        self.buses={}
        self.passengers={}
        self.tickets={}
        self.load()

    # saving and loading

    def load(self):
        for d in self.files.read_json("routes.json"):
            route=Route.from_dict(d)
            self.routes[route.route_id]=route

        for d in self.files.read_json("buses.json"):
            bus_class=self.BUS_TYPES[d["type"].lower()]
            bus=bus_class(d["bus_id"],d["plate"],
                          self.routes[d["route_id"]],d["departure"])

            self.buses[bus.bus_id]=bus

        for d in self.files.read_json("passengers.json"):
            passenger=Passenger.from_dict(d)
            self.passengers[passenger.passenger_id]=passenger

        for d in self.files.read_csv("tickets.csv"):
            ticket=Ticket.from_dict(d)
            self.tickets[ticket.ticket_id]=ticket
            if ticket.is_active:
                bus=self.buses.get(ticket.bus_id)
                if bus is not None:
                    bus.get_seat(ticket.seat_number).book()

    def save(self):
            self.files.write_json("routes.json",[r.to_dict() for r in self.routes.values()])
            self.files.write_json("buses.json",[r.to_dict() for r in self.buses.values()])
            self.files.write_json("passengers.json",[r.to_dict() for r in self.passengers.values()])            
            self.files.write_csv("tickets.csv",[r.to_dict() for r in self.tickets.values()],TICKET_FIELDS)

    @staticmethod
    def _next_id(prefix,existing):
            numbers=[]
            for key in existing:
                suffix=key[len(prefix):] if key.startswith(prefix) else ""
                if suffix.isdigit():
                    numbers.append(int(suffix))
            return f"{prefix}{max(numbers,default=0)+1:03d}" 

            #routes

    def add_route(self,origin,destination,distance_km,base_price):
            route=Route(self._next_id("R",self.routes),origin,destination,distance_km,base_price)
            self.routes[route.route_id]=route
            self.save()
            return route

    def search_route_by_destination(self,destination):
            target=destination.strip().lower()
            ordered=bubble_sort(list(self.routes.values()),key=lambda r:r.destination.lower())
            return binary_search(ordered,target,key=lambda r:r.destination.lower())

    def search_routes_by_destination(self,destination):
            return self.search_route_by_destination(destination)

        #Buses
                        
    def add_bus(self,bus_type,plate,route_id,departure):
        if route_id not in self.routes:
            raise NotFoundError(f"Route {route_id} not found!")
        if bus_type.lower() not in self.BUS_TYPES:
            raise InvalidInputError("The bus type must be standard or vip!")
        bus_class=self.BUS_TYPES[bus_type.lower()]
        bus=bus_class(self._next_id("B",self.buses),plate,self.routes[route_id],departure)
        self.buses[bus.bus_id]=bus
        self.save()
        return bus

    def add_Bus(self,bus_type,plate,route_id,departure):
        return self.add_bus(bus_type,plate,route_id,departure)

    def get_bus(self,bus_id):
        if bus_id not in self.buses:
            raise NotFoundError(f"Bus {bus_id} not found!")
        return self.buses[bus_id]

    def sorted_buses(self,by="price"):
        if by=="price":
            return bubble_sort(list(self.buses.values()),key=lambda b:b.calculate_price())
        if by=="departure":
            return bubble_sort(list(self.buses.values()),key=lambda b:b.departure)
        raise InvalidInputError("Sort by 'price' or 'departure'")


    #passenger

    def register_passenger(self,name,phone):
        passenger=Passenger(self._next_id("P",self.passengers),name,phone)
        self.passengers[passenger.passenger_id]=passenger
        self.save()
        return passenger

    def get_passenger(self,passenger_id):
        if passenger_id not in self.passengers:
            raise NotFoundError(f"Passenger  {passenger_id} not  found!")
        return self.passengers[passenger_id]

    #ticket

    def book_ticket(self,passenger_id,bus_id,seat_number):
        self.get_passenger(passenger_id)
        bus=self.get_bus(bus_id)
        bus.get_seat(seat_number).book()
        ticket=Ticket(self._next_id("T",self.tickets),passenger_id,bus_id,seat_number,bus.calculate_price())
        self.tickets[ticket.ticket_id]=ticket
        self.save()
        return ticket

    def cancel_ticket(self, ticket_id):
        if ticket_id not in self.tickets:
            raise NotFoundError(f"Ticket {ticket_id} not found")
        ticket = self.tickets[ticket_id]
        if not ticket.is_active:
            raise InvalidInputError("Ticket is already cancelled")
        self.buses[ticket.bus_id].get_seat(ticket.seat_number).release()
        ticket.cancel()
        self.save()
        return ticket

    def tickets_of(self, passenger_id):
        return [t for t in self.tickets.values() if t.passenger_id == passenger_id]
            
