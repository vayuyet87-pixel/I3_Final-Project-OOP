from models.route import Route
from models.bus import Bus, StandardBus, VIPBus
from utils.exceptions import NotFoundError

route = Route("R001", "Phnom Penh", "Siem Reap", 315, 12)

buses = [
    StandardBus("B001", "2A-1234", route, "2026-12-20 07:00"),
    VIPBus("B002", "2B-5678", route, "2026-12-20 13:30"),
]

# Polymorphism: the same call gives a different result for each bus
for bus in buses:
    print(bus)

# Composition: book a seat through the bus
buses[0].get_seat(5).book()
print("Free seats now:", len(buses[0].available_seats()))

try:
    buses[0].get_seat(99)
except NotFoundError as e:
    print("Caught:", e)

try:
    Bus("B003", "X", route, "2026-12-20 08:00")
except TypeError as e:
    print("Caught:", e)