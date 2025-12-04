import streamlit as st
import requests
import json

st.set_page_config(page_title="Local LLM Chat", layout="wide")

# ---- Sidebar ----
st.sidebar.title("Settings")

model_name = st.sidebar.selectbox(
    "Choose Model:", 
    ["llama3", "mistral", "llama2", "gemma"]
)

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

if st.sidebar.button("Reset Conversation"):
    st.session_state["chat_history"] = []

st.title("💬 Chat with Local LLM (Ollama)")

# ---- Chat Input ----
user_input = st.text_input("Type your message:")

# ---- Chat History Display ----
for role, msg in st.session_state["chat_history"]:
    if role == "user":
        st.markdown(f"**🧑‍💻 You:** {msg}")
    else:
        st.markdown(f"**🤖 LLM:** {msg}")

# ---- Send to Ollama ----
def query_ollama(prompt):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": model_name,
        "prompt": prompt
    }
    response = requests.post(url, json=payload, stream=True)

    answer = ""
    for line in response.iter_lines():
        if line:
            data = line.decode("utf-8")   # text → JSON string
            parsed = json.loads(data)     # convert JSON → dict
            answer += parsed.get("response", "")
    return answer

if user_input:
    st.session_state["chat_history"].append(("user", user_input))

    llm_response = query_ollama(user_input)

    st.session_state["chat_history"].append(("assistant", llm_response))

    st.rerun()
