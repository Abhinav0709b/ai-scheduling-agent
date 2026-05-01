from scheduler import schedule_tasks
from llm_service import parse_user_input, generate_explanation
from memory import get_preferences, get_calendar, add_booking


def run_agent(user_input):
    parsed = parse_user_input(user_input)

    requests = parsed.get("requests", [])

    if not requests:
        return {
            "schedule": [],
            "explanation": "Sorry, I could not understand the scheduling request clearly."
        }

    preferences = get_preferences()
    calendar = get_calendar()

    schedule = schedule_tasks(
        requests=requests,
        preferences=preferences,
        calendar=calendar
    )

    for item in schedule:
        if item.get("assigned_slot"):
            add_booking(item["assigned_slot"], item["title"])

    explanation = generate_explanation(schedule)

    return {
        "schedule": schedule,
        "explanation": explanation
    }