import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="Chatbot",
    page_icon="images/openai.png",
    layout="wide"
)

st.logo("images/logo.png")
st.title("AI Chatbot")
st.caption("A conversational interface powered by OpenAI.")

# Initialize model
if "chat_model" not in st.session_state:
    st.session_state.chat_model = "gpt-4.1"

# Get API key
api_key = st.secrets.get("API_KEY")

if "api_key" in st.session_state and st.session_state.api_key:
    api_key = st.session_state.api_key

if not api_key or api_key == "YOUR_OPENAI_KEY_HERE":
    st.warning("Please configure your OpenAI API Key.")
    st.stop()

# Initialize client
client = OpenAI(api_key=api_key)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []  

# Display previous messages
for message in st.session_state.messages:
    print(st.session_state.messages)
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
if prompt := st.chat_input("What is up?"):

    # Display user message
    st.chat_message("user").markdown(prompt)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            try:
                response = client.chat.completions.create(
                    model=st.session_state.chat_model,
                    messages=st.session_state.messages,
                    max_tokens=300,
                    stream=True
                )

                def stream_data(response):
                    for chunk in response:
                        content = chunk.choices[0].delta.content

                        if content:
                            yield content

                full_response = st.write_stream(
                    stream_data(response)
                )

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": full_response
                })

            except Exception as e:
                st.error(f"An error occurred: {e}")
