from service.file_manager import FileManager
from utils.exceptions import DataFileError

fm = FileManager("test_data")

# JSON round trip
fm.write_json("people.json", [{"id": 1, "name": "Sokha"}])
print("json:", fm.read_json("people.json"))

# Missing file
print("missing:", fm.read_json("nothing.json"))

# CSV round trip
rows = [{"ticket_id": "T001", "price": 12.0}]
fm.write_csv("tickets.csv", rows, ["ticket_id", "price"])
print("csv:", fm.read_csv("tickets.csv"))

# Corrupted file
with open("test_data/broken.json", "w") as f:
    f.write("{ this is not json")
try:
    fm.read_json("broken.json")
except DataFileError as e:
    print("Caught:", e)