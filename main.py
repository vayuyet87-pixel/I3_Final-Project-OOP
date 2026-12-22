from service.booking_system import BookingSystem
from utils.exceptions import (DataFileError,InvalidInputError,NotFoundError,SeatAlreadyBookedError)
from models.payment import get_payment


MENU="""
==========BUS TICKET RESERVATION==============
1.List buses (sorted)
2.Search route by destination
3.Add route
4.Add Bus
5.Book ticket
6.Cancel ticket
7.View passenger tickets
8.Register passenger
0.Exit


"""

def ask(prompt):
    return input(prompt).strip()


def seed_demo_data(system):
    """Create sample data on the very first run"""
    if system.routes:
        return
    system.add_route("Phnom Penh", "Siem Reap", 313, 15)
    system.add_route("Phnom Penh", "Koh Kong", 272, 14)
    system.add_route("Phnom Penh", "Kampot", 135, 10)
    system.add_bus("standard", "2A-1234", "R001", "2026-12-21 07:00")
    system.add_bus("vip", "2B-5678", "R001", "2026-12-21 13:30")
    system.add_bus("standard", "3C-4410", "R002", "2026-12-22 07:15")
    system.add_bus("standard", "4D-5521", "R003", "2026-12-22 09:00")
    system.register_passenger("Sokha Chan", "012345678")
def main():
    try:
        system=BookingSystem()
    except DataFileError as error:
        print("Error:",error)
        return
    
    seed_demo_data(system)

    while True:
        print(MENU)
        choice=ask("Choose:")
        try:
            if choice=="1":
                by=ask("Sort by(price/ departure):") or "price"
                for bus in system.sorted_buses(by):
                    print(bus)

            elif choice=="2":
                route=system.search_route_by_destination(ask("Destination:"))
                print(route if route else "No route found!")

            elif choice=="3":
                route=system.add_route(ask("Origin:"),ask("Destination:"),
                                       float(ask("Distance_km:")),
                                       float(ask("Base price:")))
                print("Added:",route)

            elif choice=="4":
                bus = system.add_bus(ask("Type (standard/vip): "), ask("Plate: "),
                                     ask("Route ID: "),
                                     ask("Departure (YYYY-MM-DD HH:MM): "))
                print("Added:", bus)

            elif choice == "5":
                bus = system.get_bus(ask("Bus ID: "))
                free = [seat.number for seat in bus.available_seats()]
                print("Free seats:", free)
                passenger_id = ask("Passenger ID: ")
                seat_number = int(ask("Seat number: "))
                method = get_payment(ask("Pay by (cash/aba/wing): "))
                ticket = system.book_ticket(passenger_id, bus.bus_id, seat_number)
                print("Booked!", ticket)
                print(method.receipt(ticket.price))
            elif choice=="6":
                print("Cancelled:",system.cancel_ticket(ask("Ticket ID:")))
            elif choice=="7":
                passenger_id=ask("Passenger ID:")
                print(system.get_passenger(passenger_id).describe())
                tickets=system.tickets_of(passenger_id)
                if tickets:
                    for ticket in tickets:
                        print(ticket)

                else:
                    print("No Tickets!")

            elif choice=="8":
                passenger=system.register_passenger(ask("Name:"),ask("Phone:"))
                print("Registered:",passenger.describe())

            elif choice=="0":
                print("Good Bye!")
                break

            else:
                print("Invalid choice, please try again")

        
                
        except ValueError:
            print("Error: please type a number where a number is needed.")        
           
        except (InvalidInputError, NotFoundError,
                SeatAlreadyBookedError, DataFileError) as error:
            print("Error:", error)
        finally:
            print("-" * 40)

if __name__=="__main__":
    main()   
    