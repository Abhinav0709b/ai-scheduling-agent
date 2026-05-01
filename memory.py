preferences_memory = {
    "John": "morning",
    "Sara": "evening",
    "Mike": "morning"
}

calendar_memory = [
    "10-11 busy",
    "3-4 busy"
]


def get_preferences():
    return preferences_memory


def get_calendar():
    return calendar_memory


def add_booking(slot, title):
    if slot:
        calendar_memory.append(f"{slot} booked for {title}")


def reset_calendar():
    global calendar_memory
    calendar_memory = [
        "10-11 busy",
        "3-4 busy"
    ]