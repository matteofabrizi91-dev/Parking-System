# parking_template.py

# # Default Parking Layout (Template)
# CAR_PARK_MATRIX_TEMPLATE (Level 1) → Floors (Level 2) → Slots (Level 3)
CAR_PARK_MATRIX_TEMPLATE = {
    "Floor 0": {
        "Price": 0,  # £ per hour
        "Slots": {
            1: {"Status": "Employee", "StartTime": None},
            2: {"Status": "Employee", "StartTime": None},
            3: {"Status": "Employee", "StartTime": None},
            4: {"Status": "Employee", "StartTime": None},
            5: {"Status": "Employee", "StartTime": None},
        }
    },
    "Floor 1": {
        "Price": 5,  # 5£ per hour
        "Slots": {
            1: {"Status": "Free", "StartTime": None},
            2: {"Status": "Free", "StartTime": None},
            3: {"Status": "Free", "StartTime": None},
            4: {"Status": "Free", "StartTime": None},
            5: {"Status": "Free", "StartTime": None},
        }
    },
    "Floor 2": {
        "Price": 4,  # 4£ per hour
        "Slots": {
            1: {"Status": "Free", "StartTime": None},
            2: {"Status": "Free", "StartTime": None},
            3: {"Status": "Free", "StartTime": None},
            4: {"Status": "Free", "StartTime": None},
            5: {"Status": "Free", "StartTime": None},
        }
    },
    "Floor 3": {
        "Price": 3,  # 3£ per hour
        "Slots": {
            1: {"Status": "Free", "StartTime": None},
            2: {"Status": "Free", "StartTime": None},
            3: {"Status": "Free", "StartTime": None},
            4: {"Status": "Free", "StartTime": None},
            5: {"Status": "Free", "StartTime": None},
        }
    },
    "Floor 4": {
        "Price": 2,  # 2£ per hour
        "Slots": {
            1: {"Status": "Free", "StartTime": None},
            2: {"Status": "Free", "StartTime": None},
            3: {"Status": "Free", "StartTime": None},
            4: {"Status": "Free", "StartTime": None},
            5: {"Status": "Free", "StartTime": None},
        }
    },
    "Floor 5": {
        "Price": 1,  # 1£ per hour
        "Slots": {
            1: {"Status": "Free", "StartTime": None},
            2: {"Status": "Free", "StartTime": None},
            3: {"Status": "Free", "StartTime": None},
            4: {"Status": "Free", "StartTime": None},
            5: {"Status": "Free", "StartTime": None},
        }
    }
}