from datetime import datetime

class Ticket:
    Active="Active"
    Cancelled="Cancelled"
    def __init__(self,ticket_id,passenger_id,bus_id,seat_number,price,status="Active",booked_at=None):
        self.ticket_id=ticket_id
        self.passenger_id=passenger_id
        self.bus_id=bus_id
        self.seat_number=int(seat_number)
        self.price=float(price)
        self.status=status
        self.booked_at=booked_at or datetime.now().strftime("%Y-%m-%d %H:%M")

    @property

    def is_active(self):
        return self.status== Ticket.Active
    def cancel(self):
        self.status=Ticket.Cancelled

    def to_dict(self):
        return {
            "ticket_id": self.ticket_id,
            "passenger_id": self.passenger_id,
            "bus_id": self.bus_id,
            "seat_number": self.seat_number,
            "price": self.price,
            "status": self.status,
            "booked_at": self.booked_at,
        }

    @classmethod

    def from_dict(cls,data):
        return cls(
            data["ticket_id"],data["passenger_id"],
            data["bus_id"],data["seat_number"],
            data["price"],data["status"],
            data["booked_at"]

        )
    def __str__(self):
        return (f"{self.ticket_id} | passenger {self.passenger_id} | bus {self.bus_id} "
                f"| seat {self.seat_number} | ${self.price:.2f} | {self.status}")    