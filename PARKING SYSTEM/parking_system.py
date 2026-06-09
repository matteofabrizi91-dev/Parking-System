# parking_system.py
# This module handles user interactions for the parking system.

from parking_data import load_parking_data, save_parking_data, reset_parking_data

import time

def display_parking_price_status():
    """Displays parking prices first, then asks for a floor to check status."""
    parking_data = load_parking_data()
    
    # Display prices for all floors first
    print("\n🚗 Parking Prices:")
    for floor, details in parking_data.items():
        print(f"{floor} - Price: {details['Price']}")
    
    # Ask user to select a floor
    floor_number = input("\nEnter the floor number to check status: ")
    floor_key = f"Floor {floor_number}"
    
    if floor_key in parking_data:
        print(f"\n🚗 Parking Status for {floor_key}:")
        for slot, status in parking_data[floor_key]['Slots'].items():
            print(f"  Slot {slot}: {status}")
    else:
        print("⚠️ Invalid floor number. Please try again.")

    print("\n")


def check_in_parking_slot():
    """Allows the user to reserve the first available parking slot, starting a timer."""
    parking_data = load_parking_data()
    floor_number = input("Enter the floor number you want to park in: ")
    floor_key = f"Floor {floor_number}"

    if floor_key in parking_data:
        # Iterate through all slots on the selected floor
        for slot, details in parking_data[floor_key]['Slots'].items():
            # Check if the slot is free
            if details["Status"] == "Free":
                # Mark the slot as occupied and store the check in time
                details["Status"] = "Occupied"
                details["StartTime"] = time.time()
                save_parking_data(parking_data)
                print(f"✅ Slot {slot} on {floor_key} is now reserved. Timer started.")
                return
        
        print("❌ No free slots available on this floor.")
    else:
        print("⚠️ Invalid floor number. Please try again.")



def check_out_parking_slot():
    """Handles parking checkout by calculating total cost and freeing the slot."""
    parking_data = load_parking_data()
    floor_number = input("Enter the floor number of your parked car: ")

    # Validate numeric floor number
    if not floor_number.isdigit():
        print("⚠️ Please enter a valid numeric floor number.")
        return
    
    floor_key = f"Floor {floor_number}"

    if floor_key in parking_data:
        print(f"\n🚗 Parking Status for {floor_key}:")
        for slot, details in parking_data[floor_key]["Slots"].items():
            print(f"  Slot {slot}: {details['Status']}")

        slot_number = input("Enter the slot number you are checking out from: ")
        print(slot_number)

        try:
            slot_number = int(slot_number)
            slot_key = str(slot_number)  # Convert user input to string for JSON compatibility

            # Debugging: Print available slot keys and user input
            print(f"DEBUG: Available slot keys in {floor_key}: {list(parking_data[floor_key]['Slots'].keys())}")
            print(f"DEBUG: User entered slot number: {slot_key}")

            if slot_key in parking_data[floor_key]["Slots"]:  # Now correctly compares strings
                slot_details = parking_data[floor_key]["Slots"][slot_key]

                if slot_details["Status"] == "Occupied":
                    start_time = slot_details["StartTime"]
                    
                    if start_time is None:
                        print("⚠️ No valid start time recorded. Cannot calculate cost.")
                        return

                    # Calculate total parking time in hours
                    total_time = (time.time() - start_time) / 3600
                    total_price = round(total_time * parking_data[floor_key]["Price"], 2)

                    # Reset slot to free
                    slot_details["Status"] = "Free"
                    slot_details["StartTime"] = None
                    save_parking_data(parking_data)

                    # Display checkout confirmation and total cost
                    print(f"✅ You have checked out from Slot {slot_number} on {floor_key}.")
                    print(f"💰 Total cost: {total_price} £ for {round(total_time, 2)} hours.")
                else:
                    print("⚠️ This slot is already free or was not occupied.")
            else:
                print("⚠️ Invalid slot number. Please enter a valid number.")
        except ValueError:
            print("⚠️ Please enter a valid slot number.")
    else:
        print("⚠️ Invalid floor number. Please try again.")




def main_menu():
    """Displays the main menu for user interaction."""
    while True:
        print("\n🚗 Parking System Menu")
        print("1. View Parking Prices and Status")
        print("2. Reserve a Parking Slot")
        print("3. Check out")
        print("4. Reset Parking Data")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ")
        
        if choice == "1":
            display_parking_price_status()
        elif choice == "2":
            check_in_parking_slot()
        elif choice == "3":
            check_out_parking_slot()
        elif choice == "4":
            reset_parking_data()
            print("✅ Parking data has been reset.")
        elif choice == "5":
            print("👋 Exiting Parking System. Goodbye!")
            break
        else:
            print("⚠️ Invalid option. Please choose again.")

if __name__ == "__main__":
    main_menu()


