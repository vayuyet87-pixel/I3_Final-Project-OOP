from abc import ABC, abstractmethod
from utils.exceptions import NotFoundError
from models.seat import Seat

class Bus(ABC):
    seat_count=0
    bus_type="Bus"
    def __init__(self,bus_id,plate,route,departure):
        self.bus_id=bus_id
        self.route=route
        self.plate=plate
        self.departure=departure
        self.seats=[Seat(n) for n in range(1,self.seat_count+1)]

    @abstractmethod
    def calculate_price(self):
        pass

    def get_seat(self,number):
        number=int(number)
        for seat in self.seats:
            if seat.number==number:
                return seat
        raise NotFoundError(f"The seat {number} not found in the bus {self.bus_id}")

    def to_dict(self):
        return {
            "bus_id": self.bus_id,
            "plate": self.plate,
            "type": self.bus_type,
            "route_id": self.route.route_id,
            "departure": self.departure,
        }

    def available_seat(self):
        return [seat for seat in self.seats if not seat.is_booked]

    def available_seats(self):
        return self.available_seat()

    def __str__(self):
        return (
            f"{self.bus_id},{self.bus_type} | {self.plate} | {self.route}"
            f" | {self.departure}, ${self.calculate_price():.2f}"
            f" | The free seats: {sum(1 for seat in self.available_seats())}"
        )

class StandardBus(Bus):
    seat_count=40
    bus_type="StandardBus"

    def calculate_price(self):
        return self.route.base_price

class VIPBus(Bus):
    seat_count=20
    bus_type="VIP"

    def calculate_price(self):
        return self.route.base_price *1.5

