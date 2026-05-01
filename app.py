from fastapi import FastAPI
from agent import run_agent
from memory import get_calendar, reset_calendar

app = FastAPI()


@app.get("/")
def home():
    return {"message": "AI Scheduling Agent Running 🚀"}


@app.get("/calendar")
def calendar():
    return {
        "calendar": get_calendar()
    }


@app.post("/reset-calendar")
def reset():
    reset_calendar()
    return {
        "message": "Calendar reset successfully",
        "calendar": get_calendar()
    }


@app.post("/chat")
def chat(data: dict):
    user_input = data.get("message", "")

    if not user_input:
        return {"error": "Please provide a message."}

    result = run_agent(user_input)

    return {
        "input": user_input,
        "output": result
    }