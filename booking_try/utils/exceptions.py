class SeatAlreadyBookedError(Exception):
    """Raised when someone tries to book the seat that ies already taken"""
class InvalidInputError(Exception):
    """Raise when name,phone number or other information input is invalid"""
class NotFoundError(Exception):
    """Raise when route,ticket,bus or passenger does exist"""

class DataFileError(Exception):
    """Raise when a data file is damaged and cannot be read"""

