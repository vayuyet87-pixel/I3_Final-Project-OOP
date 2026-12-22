import shutil
from service.booking_system import BookingSystem
from utils.exceptions import SeatAlreadyBookedError

shutil.rmtree("test_system", ignore_errors=True)    # start clean every run

s = BookingSystem("test_system")
s.add_route("Phnom Penh", "Siem Reap", 315, 12)
s.add_route("Phnom Penh", "Sihanoukville", 230, 9)
s.add_Bus("standard", "2A-1234", "R001", "2026-12-20 07:00")
s.add_Bus("vip", "2B-5678", "R001", "2026-12-20 13:30")
s.register_passenger("Sokha Chan", "012345678")

t = s.book_ticket("P001", "B001", 5)
print("booked:", t.ticket_id, t.seat_number, t.price)

try:
    s.book_ticket("P001", "B001", 5)
except SeatAlreadyBookedError as e:
    print("Caught:", e)

for bus in s.sorted_buses("price"):
    print(bus.bus_id, bus.calculate_price())

print("found:", s.search_routes_by_destination("siem reap").destination)

s.cancel_ticket("T001")
print("free after cancel:", len(s.get_bus("B001").available_seats()))

s.book_ticket("P001", "B001", 7)

s2 = BookingSystem("test_system")                   # reload from the files
print("reloaded:", len(s2.tickets), s2.tickets["T001"].status,
      len(s2.get_bus("B001").available_seats()))