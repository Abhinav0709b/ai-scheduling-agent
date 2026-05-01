import requests
import json
import re

OLLAMA_URL = "http://localhost:11434/api/generate"


def call_llm(prompt):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )
        response.raise_for_status()
        return response.json().get("response", "")
    except Exception as e:
        print("LLM Error:", e)
        return ""


def fallback_parse(user_text):
    text = user_text.lower()
    requests_list = []

    pattern = r"(meeting|interview|event)\s+with\s+([a-zA-Z]+)(?:\s+at\s+(\d+\s*(?:am|pm)|morning|afternoon|evening|night))?"
    matches = re.findall(pattern, text)

    for task_type, person, time in matches:
        requests_list.append({
            "type": task_type,
            "title": f"{task_type.title()} with {person.title()}",
            "participants": [person.title()],
            "time": time.replace(" ", "") if time else None
        })

    return {"requests": requests_list}


def parse_user_input(user_text):
    prompt = f"""
You are a scheduling request parser.

Extract all scheduling tasks from the user message.

User message:
"{user_text}"

Rules:
- Return ONLY valid JSON.
- Do not add explanation.
- type must be exactly one of: meeting, interview, event.
- Never return "meeting/interview/event".
- Extract participant names.
- Extract time if mentioned, like 4pm, 1pm, 10am.
- Also extract shift words if mentioned: morning, afternoon, evening, night.
- If time is not mentioned, use null.

Shift meaning:
- morning = 9 AM to 12 PM
- afternoon = 12 PM to 4 PM
- evening = 4 PM to 7 PM

JSON format:
{{
  "requests": [
    {{
      "type": "meeting",
      "title": "Meeting with John",
      "participants": ["John"],
      "time": "4pm"
    }}
  ]
}}
"""

    raw_output = call_llm(prompt)

    try:
        match = re.search(r"\{.*\}", raw_output, re.DOTALL)
        if match:
            parsed = json.loads(match.group())

            valid_requests = []
            for req in parsed.get("requests", []):
                task_type = str(req.get("type", "")).lower().strip()

                if task_type not in ["meeting", "interview", "event"]:
                    continue

                participants = req.get("participants", [])

                valid_requests.append({
                    "type": task_type,
                    "title": req.get("title") or f"{task_type.title()} with {', '.join(participants)}",
                    "participants": participants,
                    "time": req.get("time")
                })

            if valid_requests:
                return {"requests": valid_requests}

    except Exception as e:
        print("JSON Parse Error:", e)
        print("Raw LLM Output:", raw_output)

    return fallback_parse(user_text)


def generate_explanation(schedule):
    prompt = f"""
You are an AI scheduling assistant.

Final schedule:
{schedule}

Instructions:
- Write explanation in plain text.
- Do not use bullet points.
- Do not use markdown.
- Do not use numbered lists.
- Avoid newline formatting.
- Use simple sentences.
- Keep it short and clear.
- If multiple tasks request the same time, explain that the higher priority task gets that slot.
- Do not say there was no conflict if other tasks requested the same time.

Explain:
- Which task kept original time.
- Which tasks were moved.
- Why, based on conflict, availability, and priority.

Output should look like normal human speech.
"""

    explanation = call_llm(prompt)

    if not explanation:
        return "The schedule was created using task priority, calendar availability, and participant preferences."

    explanation = explanation.replace("\n", " ").replace("*", "").strip()
    return explanation