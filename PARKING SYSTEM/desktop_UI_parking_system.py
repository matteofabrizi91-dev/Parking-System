import tkinter as tk
from tkinter import messagebox
from parking_data import load_parking_data, save_parking_data, reset_parking_data
import time

# Function to display parking status
def display_parking_status():
    parking_data = load_parking_data()
    text_area.delete("1.0", tk.END)  # Clear previous content

    for floor, details in parking_data.items():
        text_area.insert(tk.END, f"\n{floor} - Price: {details['Price']} £/hour\n")
        for slot, slot_info in details["Slots"].items():
            text_area.insert(tk.END, f"  Slot {slot}: {slot_info['Status']}\n")

# Function to reserve a slot (Check-in)
def check_in():
    floor_number = entry_floor.get()
    floor_key = f"Floor {floor_number}"
    parking_data = load_parking_data()

    if floor_key in parking_data:
        for slot, slot_info in parking_data[floor_key]["Slots"].items():
            if slot_info["Status"] == "Free":
                slot_info["Status"] = "Occupied"
                slot_info["StartTime"] = time.time()  # Store check-in time
                save_parking_data(parking_data)
                messagebox.showinfo("Success", f"✅ Slot {slot} on {floor_key} is now reserved.")
                display_parking_status()
                return
        messagebox.showwarning("No Slots", "❌ No free slots available on this floor.")
    else:
        messagebox.showerror("Invalid Floor", "⚠️ Please enter a valid floor number.")

# Function to check out
def check_out():
    """Handles parking checkout by calculating total cost and freeing the slot."""
    floor_number = entry_floor.get()
    slot_number = entry_slot.get()

    # Validate inputs
    if not floor_number.isdigit() or not slot_number.isdigit():
        messagebox.showerror("Invalid Input", "⚠️ Please enter valid numbers for floor and slot.")
        return

    floor_key = f"Floor {floor_number}"
    slot_key = str(int(slot_number))  # Convert slot number to string for compatibility

    parking_data = load_parking_data()

    if floor_key in parking_data:
        if slot_key in parking_data[floor_key]["Slots"]:  # Compare as string
            slot_info = parking_data[floor_key]["Slots"][slot_key]

            if slot_info["Status"] == "Occupied":
                start_time = slot_info["StartTime"]

                if start_time is None:
                    messagebox.showerror("Error", "⚠️ No valid start time recorded.")
                    return

                # Calculate total parking time in hours
                total_time = (time.time() - start_time) / 3600
                total_price = round(total_time * parking_data[floor_key]["Price"], 2)

                # Reset slot to free
                slot_info["Status"] = "Free"
                slot_info["StartTime"] = None
                save_parking_data(parking_data)

                messagebox.showinfo("Checkout Complete", f"✅ Total cost: {total_price} £ for {round(total_time, 2)} hours.")
                display_parking_status()
            else:
                messagebox.showwarning("Invalid", "⚠️ This slot is already free.")
        else:
            messagebox.showerror("Invalid Slot", f"⚠️ Slot {slot_key} does not exist on {floor_key}.")
    else:
        messagebox.showerror("Invalid Floor", "⚠️ Please enter a valid floor number.")




# Function to reset parking data
def reset_data():
    reset_parking_data()
    display_parking_status()
    messagebox.showinfo("Reset", "✅ Parking data has been reset.")

# Create main Tkinter window
root = tk.Tk()
root.title("Parking System UI")
root.geometry("500x500")

# Labels and Input Fields
tk.Label(root, text="Enter Floor Number:").pack()
entry_floor = tk.Entry(root)
entry_floor.pack()

tk.Label(root, text="Enter Slot Number (for checkout):").pack()
entry_slot = tk.Entry(root)
entry_slot.pack()

# Buttons
tk.Button(root, text="Show Parking Status", command=display_parking_status).pack(pady=5)
tk.Button(root, text="Check In (Reserve Slot)", command=check_in).pack(pady=5)
tk.Button(root, text="Check Out", command=check_out).pack(pady=5)
tk.Button(root, text="Reset Parking Data", command=reset_data).pack(pady=5)

# Text Area to Display Parking Status
text_area = tk.Text(root, height=20, width=60)
text_area.pack()

# Load parking status when UI starts
display_parking_status()

# Run the Tkinter GUI
root.mainloop()
