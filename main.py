import streamlit as st
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

# --- INITIAL SETUP ---
load_dotenv()
st.set_page_config(page_title="🛡️ Insurance Advisor AI", layout="centered")
st.title("🛡️ Insurance Advisor AI")
st.subheader("Professional guidance on your terms.")

# Initialize the Model
api_key = os.getenv("GEMINI_API_KEY")
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite", 
    google_api_key=api_key,
    temperature=0.2
)

# --- PERSONA & HISTORY ---
SYSTEM_PROMPT = SystemMessage(content="""
You are a Professional Insurance Advisor. 
Explain complex terms simply. Be empathetic but factual.
Rules:
- Use bullet points for clarity.
- Remind users that premiums depend on personal risk factors.
- If you don't know an answer, don't guess.
""")

# Initialize chat history in session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        SYSTEM_PROMPT,
        AIMessage(content="Hello! I'm your Insurance Advisor. How can I help you understand your policy or coverage today?")
    ]

# --- UI: DISPLAY CHAT ---
# We skip index 0 because it's the hidden System Instruction
for message in st.session_state.chat_history[1:]:
    if isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)
    elif isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)

# --- UI: USER INPUT ---
user_input = st.chat_input("Ask about premiums, coverage, or claims...")

if user_input:
    # 1. Add user message to state and display
    st.session_state.chat_history.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    # 2. Generate response
    with st.chat_message("assistant"):
        with st.spinner("Analyzing policy details..."):
            try:
                response = llm.invoke(st.session_state.chat_history)
                st.markdown(response.content)
                st.session_state.chat_history.append(AIMessage(content=response.content))
            except Exception as e:
                st.error(f"Error: {e}")

#python -m streamlit run dummy.py