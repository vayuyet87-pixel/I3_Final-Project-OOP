from models.route import Route
from service.algorithm import bubble_sort, linear_search, binary_search

# 1. Plain numbers
numbers = [5, 2, 9, 1]
print(bubble_sort(numbers))             # [1, 2, 5, 9]
print(numbers)                          # [5, 2, 9, 1]  (original unchanged)

# 2. Objects
routes = [
    Route("R001", "Phnom Penh", "Siem Reap", 315, 12),
    Route("R002", "Phnom Penh", "Sihanoukville", 230, 9),
    Route("R003", "Phnom Penh", "Battambang", 290, 11),
]

print("--- sorted by price ---")
for r in bubble_sort(routes, key=lambda r: r.base_price):
    print(r)

print("--- linear search ---")
for r in linear_search(routes, "Siem Reap", key=lambda r: r.destination):
    print(r)

print("--- binary search (sort first) ---")
by_dest = bubble_sort(routes, key=lambda r: r.destination)
print(binary_search(by_dest, "Battambang", key=lambda r: r.destination))
print(binary_search(by_dest, "Kampot", key=lambda r: r.destination))