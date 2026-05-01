def normalize_time(time_str):
    if not time_str:
        return None

    time_str = str(time_str).lower().replace(" ", "")

    mapping = {
        "morning": "9-10",
        "afternoon": "1-2",
        "evening": "4-5",
        "night": "6-7",

        "9am": "9-10",
        "10am": "10-11",
        "11am": "11-12",
        "12pm": "12-1",
        "1pm": "1-2",
        "2pm": "2-3",
        "3pm": "3-4",
        "4pm": "4-5",
        "5pm": "5-6",
        "6pm": "6-7"
    }

    return mapping.get(time_str)


def slot_to_display_time(slot):
    mapping = {
        "9-10": "9:00 AM - 10:00 AM",
        "10-11": "10:00 AM - 11:00 AM",
        "11-12": "11:00 AM - 12:00 PM",
        "12-1": "12:00 PM - 1:00 PM",
        "1-2": "1:00 PM - 2:00 PM",
        "2-3": "2:00 PM - 3:00 PM",
        "3-4": "3:00 PM - 4:00 PM",
        "4-5": "4:00 PM - 5:00 PM",
        "5-6": "5:00 PM - 6:00 PM",
        "6-7": "6:00 PM - 7:00 PM"
    }

    return mapping.get(slot, slot)