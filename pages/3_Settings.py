import streamlit as st 
import os

st.set_page_config(page_title="Settings", page_icon="⚙", layout="wide")
st.logo("images/logo.png")
st.caption("Manage your API keys and select models for each tool.")

#MODEL LIST
CHAT_MODELS = ['gpt-4.1']

#Init defaults
if "chat_model" not in st.session_state:
    st.session_state.chat_model = CHAT_MODELS[0]
if "api_key" not in st.session_state:
    st.session_state.api_key = st.secrets.get("API_KEY")

st.header("🔑 API Configuration")
api_key_input = st.text_input("OPENAI API key", value=st.session_state.api_key, type="password",
                              help="Enter your OPENAI API Key. This will override the secret file")

if st.button("Save API key"):
    if api_key_input:
        st.session_state.api_key = api_key_input
        st.success("API Key saved securely in session state!")
    else:
        st.error("Please enter a valid API key.")

st.divider()
st.header("🧠 Model Selection")

# col1 = st.columns(1)
# with col1:
#     st.subheader("💭 ChatBot Model")
    