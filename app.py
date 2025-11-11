import os
import pandas as pd
import streamlit as st
from langchain.llms import OpenAI
from langchain.agents import create_pandas_dataframe_agent
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

# Streamlit page setup
st.set_page_config(page_title="Dumroo Admin AI Query Tool", layout="centered")
st.title("🎓 Dumroo Admin AI Query Tool")

st.markdown("""
Ask natural questions like:
- "Which students haven’t submitted their homework yet?"
- "Show me performance data for Grade 8 from last week"
- "List all upcoming quizzes scheduled for next week"
""")

# --- Simulated Admin Context (Role-Based Access Scope) ---
admin_context = {
    "name": "Ms. Neha Kapoor",
    "grade": 8,
    "class": "A",
    "region": "North"
}

st.sidebar.header("🛡️ Admin Context")
st.sidebar.write(f"**Admin:** {admin_context['name']}")
st.sidebar.write(f"**Grade:** {admin_context['grade']}")
st.sidebar.write(f"**Class:** {admin_context['class']}")
st.sidebar.write(f"**Region:** {admin_context['region']}")

# --- Load Student Dataset ---
data = pd.read_csv("students_data.csv")

# --- Apply Access Control (Admin can only view own grade/class/region) ---
filtered_data = data[
    (data["grade"] == admin_context["grade"]) &
    (data["class"] == admin_context["class"]) &
    (data["region"] == admin_context["region"])
]

st.subheader("📘 Your Accessible Student Data")
st.dataframe(filtered_data)

# --- Natural Language Query Input ---
user_query = st.text_input("💬 Ask a question about your class data:")

if user_query:
    try:
        llm = OpenAI(temperature=0, openai_api_key=openai_api_key)
        agent = create_pandas_dataframe_agent(llm, filtered_data, verbose=False)
        response = agent.run(user_query)
        st.success("✅ AI Response:")
        st.write(response)
    except Exception as e:
        st.error(f"⚠️ Error: {e}")
