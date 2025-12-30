# ai_agent-model-

# AI Personal Productivity Agent (LangGraph + MCP)

This project is an AI Personal Productivity Agent built using **LangGraph**.  
The agent helps users manage tasks, perform scheduling, and interact conversationally.  
It is exposed as a **Model Context Protocol (MCP) server**, allowing external tools to invoke it.

---

## 🚀 Features

- Deterministic intent extraction (no external LLM dependency)
- Agentic reasoning using LangGraph
- Task memory and conversation logging
- Tool-based task execution (scheduling simulation)
- Self-reflection step after execution
- Streamlit-based user interface
- MCP server exposure for external integration (e.g., GitHub MCP)

---

## 🧠 Architecture Overview

User Input
↓
Think Node (Intent Extraction)
↓
Store Node (Memory + Logs)
↓
Act Node (Tools Execution)
↓
Verify Node (Self-Reflection)
↓
End

LangGraph orchestrates the entire flow.

---

## 🛠️ Tech Stack

- Python
- LangGraph
- FastAPI
- Streamlit
- MCP (Model Context Protocol)

---
.
├── agent.py # LangGraph agent
├── tools.py # Tools & intent extraction
├── memory.py # Task memory and logs
├── mcp_server.py # MCP HTTP server
├── app.py # Streamlit UI
├── mcp.json # MCP configuration

##How to start the agent 
1 START THE MCP SERVER 
uvicorn mcp_server:app --host 0.0.0.0 --port 3333
2 RUN STREAMLIT.UI
streamlit run app.py
Example:-
Schedule a 2 hour coding session after lunch
##Agent should return
Scheduled coding session for 120 minutes. 
And a green block saying Task done successfully

