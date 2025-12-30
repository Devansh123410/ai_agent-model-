# mcp_server.py
from fastapi import FastAPI
from pydantic import BaseModel
from agent import build_agent

app = FastAPI()
agent = build_agent()

# ---------- MCP Input Schema ----------
class AgentRequest(BaseModel):
    input: str

# ---------- MCP Tool Endpoint ----------
@app.post("/run")
def run_agent(req: AgentRequest):
    state = {
        "user_input": req.input,
        "intent": "",
        "task": None,
        "duration": None,
        "messages": [],
        "status": ""
    }

    result = agent.invoke(state)

    return {
        "response": result["messages"][-1].content,
        "status": result["status"]
    }
