# agent.py
from typing import TypedDict, Optional
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage

from memory import store_input, save_conversation
from tools import chat_with_user, schedule_calendar_task, extract_intent

# -------------------- Agent State --------------------
class AgentState(TypedDict):
    user_input: str
    intent: str
    task: Optional[str]
    duration: Optional[int]
    messages: list
    status: str


def think_input(state: AgentState) -> AgentState:
    intent_data = extract_intent(state["user_input"])

    state["intent"] = intent_data["intent"]
    state["task"] = intent_data["task"]
    state["duration"] = intent_data["duration"]

    state["messages"].append(HumanMessage(content=state["user_input"]))
   
    return state


def store_node(state: AgentState) -> AgentState:
    store_input(
        intent=state["intent"],
        task=state["task"],
        duration=state["duration"]
    )
    save_conversation(state["messages"])
    return state


def act_input(state: AgentState) -> AgentState:
    if state["intent"] == "schedule":
        schedule_calendar_task(state["task"], state["duration"])
        reply = f"Scheduled {state['task']} for {state['duration']} minutes."
    else:
        reply = chat_with_user(state["user_input"])

    state["messages"].append(AIMessage(content=reply))
    return state


def verify_input(state: AgentState) -> AgentState:
    state["status"] = "Task done successfully"
  
    return state

def build_agent():
    graph = StateGraph(AgentState)

    graph.add_node("think_input", think_input)
    graph.add_node("store_input", store_node)
    graph.add_node("act_input", act_input)
    graph.add_node("verify_input", verify_input)

    graph.set_entry_point("think_input")
    graph.add_edge("think_input", "store_input")
    graph.add_edge("store_input", "act_input")
    graph.add_edge("act_input", "verify_input")
    graph.add_edge("verify_input", END)

    return graph.compile()
