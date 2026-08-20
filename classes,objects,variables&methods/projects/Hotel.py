class Room:
    def __init__(self, room_number, room_type, price):
        self.room_number = room_number
        self.room_type = room_type
        self.price = price
        self.available = True


class Customer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone


class Booking:
    def __init__(self, customer, room, days):
        self.customer = customer
        self.room = room
        self.days = days

    def bill(self):
        return self.room.price * self.days

    def display(self):
        print("Customer:", self.customer.name)
        print("Phone:", self.customer.phone)
        print("Room:", self.room.room_number)
        print("Room Type:", self.room.room_type)
        print("Days:", self.days)
        print("Bill:", self.bill())


rooms = [
    Room(101, "Single", 1500),
    Room(102, "Double", 2500),
    Room(103, "Deluxe", 4000)
]

bookings = []


def display_rooms():
    for room in rooms:
        status = "Available" if room.available else "Booked"
        print(room.room_number, room.room_type, room.price, status)


def book_room():
    display_rooms()

    room_number = int(input("Enter Room Number: "))

    selected_room = None

    for room in rooms:
        if room.room_number == room_number:
            selected_room = room

    if selected_room is None:
        print("Room not found")
        return

    if not selected_room.available:
        print("Room already booked")
        return

    name = input("Customer Name: ")
    phone = input("Phone Number: ")
    days = int(input("Number of Days: "))

    customer = Customer(name, phone)
    booking = Booking(customer, selected_room, days)

    selected_room.available = False
    bookings.append(booking)

    print("Room booked successfully")
    booking.display()


while True:
    print("\n--- Hotel Management System ---")
    print("1. Display Rooms")
    print("2. Book Room")
    print("3. Display Bookings")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        display_rooms()

    elif choice == 2:
        book_room()

    elif choice == 3:
        for booking in bookings:
            booking.display()
            print()

    elif choice == 4:
        break

    else:
        print("Invalid choice")