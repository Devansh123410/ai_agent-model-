# memory.py
from datetime import datetime
from langchain_core.messages import HumanMessage, AIMessage

TASK_DB = []

def store_input(intent, task, duration):
    if intent == "schedule":
        TASK_DB.append({
            "task": task,
            "duration": duration,
            "time": datetime.now().isoformat()
        })

def save_conversation(messages):
    with open("conversation_log.txt", "a") as f:
        for msg in messages:
            role = "Human" if isinstance(msg, HumanMessage) else "AI"
            f.write(f"{role}: {msg.content}\n")
        f.write("\n---\n")
