import streamlit as st

from intent.classifier import detect_intent
from llm.sql_generator import SQLGenerator
from security.sql_validator import validate_sql
from db.executor import execute_sql

# -----------------------------
# Streamlit Config
# -----------------------------
st.set_page_config(
    page_title="SQL Chatbot",
    layout="wide"
)

st.title("🧠 SQL Database Chatbot")
st.caption("Natural Language → SQL (CRUD) using GPT-OSS")

# -----------------------------
# Initialize Components
# -----------------------------
@st.cache_resource
def load_llm():
    return SQLGenerator()

sql_generator = load_llm()

# -----------------------------
# Session State
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Display Chat History
# -----------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -----------------------------
# Chat Input
# -----------------------------
user_input = st.chat_input(
    "Ask me to read, add, update, or delete data..."
)

if user_input:
    # Show user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # -----------------------------
    # Chatbot Processing
    # -----------------------------
    try:
        # 1. Detect intent
        intent = detect_intent(user_input)

        # 2. Generate SQL
        sql_query = sql_generator.generate_sql(
            user_input=user_input,
            intent=intent
        )

        # 3. Validate SQL
        validate_sql(sql_query, intent)

        # 4. Execute SQL
        result = execute_sql(sql_query)

        # 5. Prepare response
        if intent == "READ":
            response = f"### 📊 Query Result\n```\n{result}\n```"
        else:
            response = f"✅ **{intent} operation completed successfully.**"

    except Exception as e:
        response = f"❌ **Error:** {str(e)}"

    # -----------------------------
    # Show Assistant Message
    # -----------------------------
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    with st.chat_message("assistant"):
        st.markdown(response)
