# app.py
import streamlit as st
from agent import build_agent

agent = build_agent()

st.title("🧠 AI Personal Productivity Agent (LangGraph Only)")

user_input = st.text_input("Enter your task or message")

if st.button("Submit"):
    state = {
        "user_input": user_input,
        "intent": "",
        "task": None,
        "duration": None,
        "messages": [],
        "status": ""
    }

    result = agent.invoke(state)

    st.subheader("Conversation")
    for msg in result["messages"]:
        st.write(msg.content)

    st.success(result["status"])
