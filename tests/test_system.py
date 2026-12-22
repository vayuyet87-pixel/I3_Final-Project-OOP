import os
import sys
import tempfile
import unittest


# let the tests find your project folders (models, service, utils)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.ticket import Ticket
from service.algorithm import bubble_sort, binary_search
from service.booking_system import BookingSystem
from utils.exceptions import InvalidInputError, SeatAlreadyBookedError
from models.payment import get_payment

class TestBookingSystem(unittest.TestCase):
    def setUp(self):
        self.system = BookingSystem(tempfile.mkdtemp())
        self.system.add_route("Phnom Penh", "Siem Reap", 315, 12)
        self.system.add_bus("standard", "2A-1234", "R001", "2026-12-20 07:00")
        self.system.add_bus("vip", "2B-5678", "R001", "2026-12-20 13:30")
        self.system.register_passenger("Sokha Chan", "012345678")

    def test_polymorphic_price(self):
        self.assertEqual(self.system.get_bus("B001").calculate_price(), 12)
        self.assertEqual(self.system.get_bus("B002").calculate_price(), 18)

    def test_double_booking_is_blocked(self):
        self.system.book_ticket("P001", "B001", 5)
        with self.assertRaises(SeatAlreadyBookedError):
            self.system.book_ticket("P001", "B001", 5)

    def test_cancel_frees_seat_and_data_persists(self):
        ticket = self.system.book_ticket("P001", "B001", 7)
        self.system.cancel_ticket(ticket.ticket_id)
        reloaded = BookingSystem(self.system.files.data_dir)
        self.assertEqual(reloaded.tickets[ticket.ticket_id].status, Ticket.Cancelled)
        self.assertFalse(reloaded.get_bus("B001").get_seat(7).is_booked)

    def test_invalid_phone_is_rejected(self):
        with self.assertRaises(InvalidInputError):
            self.system.register_passenger("Dara", "abc")

    def test_sort_and_search(self):
        self.assertEqual(bubble_sort([5, 2, 9, 1]), [1, 2, 5, 9])
        route = self.system.search_routes_by_destination("siem reap")
        self.assertEqual(route.destination, "Siem Reap")
        self.assertIsNone(binary_search([1, 3, 5], 4))

    def test_payment_fees_differ(self):
        self.assertEqual(get_payment("cash").fee(100), 0)
        self.assertGreater(get_payment("wing").fee(100), get_payment("aba").fee(100))

    def test_cancel_twice_is_blocked(self):
        ticket = self.system.book_ticket("P001", "B001", 3)
        self.system.cancel_ticket(ticket.ticket_id)
        with self.assertRaises(InvalidInputError):
            self.system.cancel_ticket(ticket.ticket_id)


if __name__ == "__main__":
    unittest.main()