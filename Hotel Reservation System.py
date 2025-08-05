import json
import os
from datetime import datetime

# Room types and their rates per night
ROOM_TYPES = {
    "Single": 1000,
    "Double": 1500,
    "Suite": 2500,
    "Deluxe": 3500,
}

# File to store bookings
BOOKINGS_FILE = "bookings.json"

def load_bookings():
    """Load bookings from file"""
    if os.path.exists(BOOKINGS_FILE):
        with open(BOOKINGS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_bookings(bookings):
    """Save bookings to file"""
    with open(BOOKINGS_FILE, 'w') as f:
        json.dump(bookings, f, indent=2)

def display_menu():
    """Display the main menu"""
    print("\nHotel Reservation System")
    print("1. Book a room")
    print("2. Cancel a reservation")
    print("3. View available rooms")
    print("4. View all bookings")
    print("5. Calculate bill")
    print("6. Exit")

def get_valid_date(prompt):
    """Get a valid date input from user"""
    while True:
        date_str = input(prompt + " (DD-MM-YYYY): ")
        try:
            return datetime.strptime(date_str, "%d-%m-%Y").date()
        except ValueError:
            print("Invalid date format. Please use DD-MM-YYYY.")

def book_room(bookings):
    """Book a new room"""
    print("\nBook a Room")
    
    # Display available room types
    print("\nAvailable Room Types:")
    for i, (room_type, rate) in enumerate(ROOM_TYPES.items(), 1):
        print(f"{i}. {room_type} -Rs.{rate}/night")
    
    # Get room type choice
    while True:
        try:
            choice = int(input("Select room type (1-4): "))
            if 1 <= choice <= 4:
                room_type = list(ROOM_TYPES.keys())[choice-1]
                break
            else:
                print("Please enter a number between 1 and 4.")
        except ValueError:
            print("Please enter a valid number.")
    
    # Get guest details
    guest_name = input("Guest name: ").strip()
    while not guest_name:
        print("Guest name cannot be empty.")
        guest_name = input("Guest name: ").strip()
    
    # Get dates
    check_in = get_valid_date("Check-in date")
    check_out = get_valid_date("Check-out date")
    
    if check_out <= check_in:
        print("Check-out date must be after check-in date.")
        return
    
    # Calculate duration and cost
    duration = (check_out - check_in).days
    rate = ROOM_TYPES[room_type]
    total_cost = duration * rate
    
    # Generate booking ID
    booking_id = len(bookings) + 1001
    
    # Create booking record
    booking = {
        "id": booking_id,
        "guest": guest_name,
        "room_type": room_type,
        "check_in": check_in.strftime("%d-%m-%Y"),
        "check_out": check_out.strftime("%d-%m-%Y"),
        "rate": rate,
        "total_cost": total_cost,
        "status": "Confirmed"
    }
    
    bookings.append(booking)
    save_bookings(bookings)
    
    print(f"\nBooking confirmed! Your booking ID is {booking_id}")
    print(f"Total cost for {duration} nights: Rs.{total_cost}")

def cancel_reservation(bookings):
    """Cancel an existing reservation"""
    print("\nCancel Reservation")
    
    if not bookings:
        print("No bookings found.")
        return
    
    try:
        booking_id = int(input("Enter booking ID to cancel: "))
    except ValueError:
        print("Invalid booking ID.")
        return
    
    for booking in bookings:
        if booking["id"] == booking_id:
            print(f"\nBooking found:")
            print(f"Guest: {booking['guest']}")
            print(f"Room: {booking['room_type']}")
            print(f"Dates: {booking['check_in']} to {booking['check_out']}")
            print(f"Status: {booking['status']}")
            
            confirm = input("Are you sure you want to cancel this booking? (y/n): lower() ")
            if confirm == 'y':
                booking["status"] = "Cancelled"
                save_bookings(bookings)
                print("Booking has been cancelled.")
            return
    
    print(f"No booking found with ID {booking_id}")

def view_available_rooms():
    """Display available room types and rates"""
    print("\nAvailable Room Types:")
    print("{:<10} {:<15} {:<10}".format("Option", "Room Type", "Rate per night"))
    for i, (room_type, rate) in enumerate(ROOM_TYPES.items(), 1):
        print("{:<10} {:<15} ${:<10}".format(i, room_type, rate))

def view_all_bookings(bookings):
    """Display all booking records"""
    print("\nAll Bookings")
    if not bookings:
        print("No bookings found.")
       
        return
    
    print("{:<10} {:<20} {:<10} {:<15} {:<15} {:<10} {:<10}".format(
        "ID", "Guest", "Room", "Check-in", "Check-out", "Rate", "Status"))
    
    for booking in bookings:
        print("{:<10} {:<20} {:<10} {:<15} {:<15} Rs.{:<9} {:<10}".format(
            booking["id"],
            booking["guest"],
            booking["room_type"],
            booking["check_in"],
            booking["check_out"],
            booking["rate"],
            booking["status"]
        ))

def calculate_bill(bookings):
    """Calculate bill for a booking"""
    print("\nCalculate Bill")
    
    if not bookings:
        print("No bookings found.")
        return
    
    try:
        booking_id = int(input("Enter booking ID: "))
    except ValueError:
        print("Invalid booking ID.")
        return
    
    for booking in bookings:
        if booking["id"] == booking_id:
            print("\nBooking Details:")
            print(f"Guest: {booking['guest']}")
            print(f"Room Type: {booking['room_type']}")
            print(f"Check-in: {booking['check_in']}")
            print(f"Check-out: {booking['check_out']}")
            
            # Calculate duration
            check_in = datetime.strptime(booking["check_in"], "%d-%m-%Y").date()
            check_out = datetime.strptime(booking["check_out"], "%d-%m-%Y").date()
            duration = (check_out - check_in).days
            print(f"\nDuration: {duration} nights")
            print(f"Nightly Rate: Rs.{booking['rate']}")
            print(f"Total Cost: Rs.{booking['total_cost']}")
            return
    
    print(f"No booking found with ID {booking_id}")

def main():
    """Main program loop"""
    bookings = load_bookings()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            book_room(bookings)
        elif choice == '2':
            cancel_reservation(bookings)
        elif choice == '3':
            view_available_rooms()
        elif choice == '4':
            view_all_bookings(bookings)
        elif choice == '5':
            calculate_bill(bookings)
        elif choice == '6':
            print("Thank you for using the Hotel Reservation System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()