# Bus Ticket Reservation System

A menu-driven Python application, built with object-oriented programming,
for managing bus routes, buses, passengers and ticket reservations.

**Course:** Object-Oriented Programming, ITC (Department of Applied Mathematics and Statistics)
**Lecturer:** VANN Visal
**Author:** YET Vayu e20240092

## Features
- Add routes and buses (standard and VIP)
- Display available seats
- Book and cancel tickets, with double-booking protection
- Pay by cash, ABA or Wing, with a different fee for each method
- Register passengers with input validation
- Calculate ticket prices (VIP costs 1.5 times the standard price)
- Sort buses by price or departure time, and search routes by destination
- Save and load all data from JSON and CSV files

## Requirements
- Python 3.9 or newer
- No external packages are needed for the console application

## Installation
1. Download or clone the project:
   `git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git`
2. Open the folder in a terminal.
3. (Optional) Create a virtual environment:
   `python -m venv venv`, then activate it:
   `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)

## How to run
```
python main.py
```
Run the tests with:
```
python -m unittest discover -s tests
```

## Usage example
Booking a ticket and paying:
```
Choose: 5
Bus ID: B001
Free seats: [1, 2, 3, 4, 5, 6, ...]
Passenger ID: P001
Seat number: 5
Booked! T001 | passenger P001 | bus B001 | seat 5 | $15.00 | Active
Pay by (cash/aba/wing): wing
Paid by Wing: $15.00 + fee $0.23 = $15.23
```

Booking the same seat twice is refused:
```
Choose: 5
Bus ID: B001
Free seats: [1, 2, 3, 4, 6, ...]
Passenger ID: P001
Seat number: 5
Error: The seat number 5 is already booked
```

## Project structure
```
Project Final/
├── main.py                  menu-driven application
├── models/                  domain classes
│   ├── person.py            abstract class Person
│   ├── passenger.py         Passenger (inherits Person)
│   ├── seat.py              Seat
│   ├── route.py             Route
│   ├── bus.py               abstract Bus, StandardBus, VIPBus
│   ├── ticket.py            Ticket
│   └── payment.py           abstract Payment, CashPayment, ABAPayment, WingPayment
├── service/                 application logic
│   ├── algorithm.py         bubble sort, linear search, binary search
│   ├── file_manager.py      JSON and CSV reading and writing
│   └── booking_system.py    BookingSystem (connects everything)
├── utils/
│   ├── exceptions.py        custom exceptions
│   └── validators.py        input validation
├── Data/                    saved data files (JSON, CSV)
├── tests/test_system.py     unit tests
└── Docs/                    UML diagram, report and data sources
```

## Where each OOP concept is used
| Concept | Where |
|---|---|
| Class and object | `Seat`, `Route`, `Passenger`, `Bus`, `Ticket`, `BookingSystem` |
| Constructor | `__init__` in every class |
| Encapsulation | `Person` (`_name`, `_phone` with property setters), `Seat._is_booked` |
| Inheritance | `Passenger(Person)`, `StandardBus(Bus)`, `VIPBus(Bus)`, `CashPayment(Payment)` |
| Polymorphism | `calculate_price()` overridden in `StandardBus` and `VIPBus`; `describe()`; `fee()` in each payment class |
| Abstraction | `Person`, `Bus` and `Payment` use `ABC` and `@abstractmethod` |
| Composition | `Bus` contains `Seat` objects and a `Route`; `BookingSystem` contains buses, routes, passengers and tickets |
| Instance, class and static methods | `Ticket.cancel()`, `Passenger.from_dict()`, `Validator.is_valid_phone()` |
| Exception handling | `utils/exceptions.py`; `try/except/finally` in `file_manager.py` and `main.py` |
| File handling | `file_manager.py` reads and writes JSON (routes, buses, passengers) and CSV (tickets) |
| Searching and sorting | `algorithm.py`: bubble sort, linear search and binary search written from scratch |

## Data files
The `Data/` folder holds `routes.json`, `buses.json`, `passengers.json` and
`tickets.csv`. Sample data is created the first time you run the program.

Route distances come from Google Maps. Fares are standard-seat prices from
Giant Ibis (via Busbud and 12Go), redBus Cambodia and Omio, checked on
20 December 2026. Fares change with the operator and the booking date, so they
are examples. See `Docs/data_sources.md` for the full table.

## Acknowledgment
I used youtube to search for flow of work and AI as an assistant (Claude) for helping me doing some tasks and help me to check some bug,thinking some feature,One more thing i used them to help me drawing UML_class_diagram.
I wrote, tested and can explain the code in this project.
