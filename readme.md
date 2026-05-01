```markdown
# AI Scheduling Agent

## Overview

This project implements an AI-powered scheduling agent that understands natural language requests and schedules meetings, interviews, or events automatically.

It uses a Large Language Model (LLaMA3 via Ollama) for parsing user input and combines it with rule-based scheduling logic to handle conflicts, priorities, and time optimization.

---

## Project Goals

- Understand scheduling requests in natural language  
- Extract structured information (task, participants, time)  
- Propose ideal time slots based on availability  
- Handle conflicts intelligently  
- Prioritize interviews over meetings and events  
- Provide clear explanations for decisions  
- Demonstrate an agentic workflow using LLM + rule-based logic  

---

## Features

- Natural language input processing using LLaMA3  
- Conflict resolution and time optimization  
- Priority-based scheduling (Interview > Meeting > Event)  
- Support for time expressions like "4pm", "morning", "evening"  
- Dynamic in-memory calendar updates  
- REST API using FastAPI  
- Modular architecture for easy extension  

---

## Project Structure

```

AI Scheduling Agent/
│
├── agent.py
├── app.py
├── llm_service.py
├── memory.py
├── scheduler.py
├── utils.py
├── requirements.txt
├── readme.md
├── venv/
└── **pycache**/

```

---

## How the System Works

1. User provides input in natural language  
2. LLM parses the input into structured JSON  
3. Scheduler processes:
   - Time normalization  
   - Availability check  
   - Priority handling  
   - Conflict resolution  
4. Memory updates booked slots  
5. System returns schedule + explanation  

---

## Time Model

The system uses fixed time slots:

- Morning: 9 AM – 12 PM  
- Afternoon: 12 PM – 4 PM  
- Evening: 4 PM – 7 PM  

Internal representation:

```

9-10, 10-11, 11-12, 12-1, 1-2, 2-3, 3-4, 4-5, 5-6, 6-7

```

---

## Memory System

### Preferences

Defined in `memory.py`:

```

John → morning
Sara → evening
Mike → morning

```

Used for scoring and selecting better time slots.

---

### Calendar

Default calendar:

```

10-11 busy
3-4 busy

````

During runtime:
- New bookings are added  
- Prevents double booking  

---

## API Endpoints

### 1. Schedule Request

**POST** `/chat`

```json
{
  "message": "Schedule a meeting with John at 4pm"
}
````

---

### 2. View Calendar

**GET** `/calendar`

---

### 3. Reset Calendar

**POST** `/reset-calendar`

---

## Installation and Setup

### Step 1: Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Step 3: Install Ollama

Download from:

[https://ollama.com](https://ollama.com)

---

### Step 4: Run LLaMA3 Model

```bash
ollama run llama3
```

Keep this running.

---

### Step 5: Run FastAPI Server

```bash
uvicorn app:app --reload
```

---

### Step 6: Open API Docs

```
http://127.0.0.1:8000/docs
```

---

## Test Cases

### Conflict Handling

```json
{
  "message": "Schedule a meeting with Sara at 4pm and an interview with John at 4pm"
}
```

---

### Priority Handling

```json
{
  "message": "Schedule an interview with Mike at 4pm and a meeting with Sara at 4pm"
}
```

---

### Preference-Based Scheduling

```json
{
  "message": "Schedule a meeting with John in the morning"
}
```

---

### Busy Slot Handling

```json
{
  "message": "Schedule a meeting with Sara at 3pm"
}
```

---

### No Time Provided

```json
{
  "message": "Schedule an interview with John and a meeting with Sara"
}
```

---

## Design Decisions

* Used LLM for natural language understanding
* Used deterministic logic for scheduling
* Implemented soft constraints (reschedule instead of reject)
* Used in-memory storage for simplicity

---

## Limitations

* Memory resets when server restarts
* Limited time slot granularity
* LLM adds latency (~15–20 seconds)
* No external calendar integration

---

## Future Improvements

* Integrate with Google Calendar API
* Add persistent database
* Use faster LLM models
* Improve time range handling
* Support multi-user scheduling

---

## Summary

This project demonstrates how to build a practical AI scheduling agent by combining:

* Natural language understanding (LLM)
* Rule-based scheduling logic
* Conflict resolution and prioritization
* Simple memory system

The system is designed to be simple, explainable, and extensible.

````

