from utils import normalize_time, slot_to_display_time

PRIORITY = {
    "interview": 3,
    "meeting": 2,
    "event": 1
}

ALL_SLOTS = [
    "9-10",
    "10-11",
    "11-12",
    "12-1",
    "1-2",
    "2-3",
    "3-4",
    "4-5",
    "5-6",
    "6-7"
]


def get_free_slots(calendar):
    busy_slots = []

    for item in calendar:
        slot = item.split()[0]
        busy_slots.append(slot)

    return [slot for slot in ALL_SLOTS if slot not in busy_slots]


def score_slot(slot, participants, preferences):
    score = 0

    for person in participants:
        pref = preferences.get(person, "").lower()

        if pref == "morning":
            if slot == "9-10":
                score += 3
            elif slot in ["10-11", "11-12"]:
                score += 2

        elif pref == "afternoon":
            if slot in ["12-1", "1-2", "2-3", "3-4"]:
                score += 3

        elif pref == "evening":
            if slot == "4-5":
                score += 3
            elif slot in ["5-6", "6-7"]:
                score += 2

    return score


def choose_closest_available_slot(requested_slot, available_slots, participants, preferences):
    def slot_distance(slot):
        return abs(ALL_SLOTS.index(slot) - ALL_SLOTS.index(requested_slot))

    sorted_slots = sorted(
        available_slots,
        key=lambda s: (
            slot_distance(s),
            -score_slot(s, participants, preferences)
        )
    )

    return sorted_slots[0]


def choose_best_preference_slot(available_slots, participants, preferences):
    return max(
        available_slots,
        key=lambda s: score_slot(s, participants, preferences)
    )


def schedule_tasks(requests, preferences, calendar):
    cleaned_requests = []

    for req in requests:
        task_type = str(req.get("type", "")).lower().strip()

        if task_type not in PRIORITY:
            task_type = "meeting"

        participants = req.get("participants", [])

        cleaned_requests.append({
            "type": task_type,
            "title": req.get("title") or f"{task_type.title()} with {', '.join(participants)}",
            "participants": participants,
            "time": req.get("time")
        })

    cleaned_requests = sorted(
        cleaned_requests,
        key=lambda x: PRIORITY.get(x["type"], 0),
        reverse=True
    )

    free_slots = get_free_slots(calendar)
    booked_slots = []
    final_schedule = []

    for req in cleaned_requests:
        requested_time = req.get("time")
        requested_slot = normalize_time(requested_time)

        available_slots = [
            slot for slot in free_slots
            if slot not in booked_slots
        ]

        if not available_slots:
            final_schedule.append({
                "task": req["type"],
                "title": req["title"],
                "participants": req["participants"],
                "requested_time": requested_time,
                "assigned_slot": None,
                "assigned_time": None,
                "status": "not scheduled",
                "reason": "No available slots left",
                "priority": PRIORITY[req["type"]]
            })
            continue

        if requested_slot and requested_slot in available_slots:
            chosen_slot = requested_slot
            status = "scheduled as requested"
            reason = "Requested time was available"

        elif requested_slot and requested_slot not in available_slots:
            chosen_slot = choose_closest_available_slot(
                requested_slot,
                available_slots,
                req["participants"],
                preferences
            )
            status = "rescheduled"
            reason = "Requested time was unavailable, so the closest available slot was selected"

        else:
            chosen_slot = choose_best_preference_slot(
                available_slots,
                req["participants"],
                preferences
            )
            status = "scheduled"
            reason = "Best available slot selected based on participant preferences"

        booked_slots.append(chosen_slot)

        final_schedule.append({
            "task": req["type"],
            "title": req["title"],
            "participants": req["participants"],
            "requested_time": requested_time,
            "assigned_slot": chosen_slot,
            "assigned_time": slot_to_display_time(chosen_slot),
            "status": status,
            "reason": reason,
            "priority": PRIORITY[req["type"]]
        })

    return final_schedule