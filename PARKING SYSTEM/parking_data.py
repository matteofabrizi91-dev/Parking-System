# parking_data.py
# This module handles saving, loading, and resetting parking data using a JSON file.
# It ensures that parking reservations are stored persistently and can be reset to default when needed.

import json
from parking_template import CAR_PARK_MATRIX_TEMPLATE

FILE_NAME = "parking_data.json"  # Store the data in this file

def save_parking_data(data):
    """Saves the parking data to a JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def load_parking_data():
    """Loads the parking data from a JSON file, or resets to default if missing."""
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print("🚗 No saved parking data found. Resetting to default.")
        reset_parking_data()  # Automatically resets data
        return CAR_PARK_MATRIX_TEMPLATE

def reset_parking_data():
    """Resets the parking data to the original template."""
    save_parking_data(CAR_PARK_MATRIX_TEMPLATE)
    print("🔄 Parking data has been reset to default.")



