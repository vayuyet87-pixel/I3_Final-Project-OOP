from models.ticket import Ticket

t = Ticket("T001", "P001", "B001", 5, 12)
print(t)
print("Active?", t.is_active)

t.cancel()
print(t)
print("Active?", t.is_active)

# Save-and-load round trip
t2 = Ticket.from_dict(t.to_dict())
print(t2)
print("Same?", t2.to_dict() == t.to_dict())