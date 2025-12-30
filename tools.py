# tools.py
import re

def extract_intent(text: str) -> dict:
    text_lower = text.lower()

    if "schedule" in text_lower:
        duration = extract_duration(text_lower)
        task = extract_task(text_lower)
        return {
            "intent": "schedule",
            "task": task,
            "duration": duration
        }

    if "summarize" in text_lower:
        return {"intent": "summarize", "task": None, "duration": None}

    if "prioritize" in text_lower:
        return {"intent": "prioritize", "task": None, "duration": None}

    return {"intent": "chat", "task": None, "duration": None}

def extract_duration(text):
    match = re.search(r'(\d+)\s*(hour|hours|hr|hrs)', text)
    if match:
        return int(match.group(1)) * 60
    return None

def extract_task(text):
    if "coding" in text:
        return "coding session"
    return "general task"


def chat_with_user(text: str) -> str:
    return "I’m here to help. Tell me what you’d like to do."


def schedule_calendar_task(task: str, duration: int):
    print(f"[Calendar] Scheduled '{task}' for {duration} minutes")
