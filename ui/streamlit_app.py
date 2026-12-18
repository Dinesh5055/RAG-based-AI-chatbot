import os, uuid, requests, streamlit as st
from dotenv import load_dotenv

load_dotenv()
st.title("Company Assistant")
user = st.sidebar.text_input("Employee ID (demo only)", "E001")
if st.session_state.get("user") != user:
    st.session_state.update(user=user, sid=str(uuid.uuid4()), chat=[])
for role, text in st.session_state.chat:
    st.chat_message(role).write(text)
if q := st.chat_input("Ask a question"):
    st.chat_message("user").write(q)
    r = requests.post("http://localhost:8000/chat", timeout=900,
        headers={"x-api-key": os.getenv("API_KEY", "change-me")},
        json={"message": q, "session_id": st.session_state.sid, "user_id": user})
    a = r.json()["answer"] if r.ok else f"Error {r.status_code}"
    st.chat_message("assistant").write(a)
    st.session_state.chat += [("user", q), ("assistant", a)]
