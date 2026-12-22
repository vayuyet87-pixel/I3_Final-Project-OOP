from utils.exceptions import SeatAlreadyBookedError
class Seat:
    def __init__(self,number):
        self.number=number
        self._is_booked=False
    @property
    def is_booked(self):
        return self._is_booked
    def book(self):
        if self._is_booked:
            raise SeatAlreadyBookedError(f"The seat number {self.number} is already booked")
        self._is_booked=True
    def release(self):
        self._is_booked=False