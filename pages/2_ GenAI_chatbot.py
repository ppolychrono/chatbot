import streamlit as st 
from openai import OpenAI
st.title("GenAI Chatbot 💭")


if "messages" not in st.session_state:
    st.session_state.messages = []
for message in st.session_state.messages:
    print(message)
    with st.chat_message(message['role']):
        st.write(message['content'])
prompt = st.chat_input("How can i Help you, Today?")
if prompt:
    st.chat_message('user').markdown(prompt)
    st.session_state.messages.append(
        {
            'role': 'user',
            'content': prompt
        }
    )    
    with st.spinner("Thinking..."):
        API_KEY = st.secrets.get("API_KEY")
        client = OpenAI(api_key=API_KEY)
        response = client.responses.create(
            model="gpt-4.1",
            input=prompt
        )
        st.chat_message('ai', avatar="🤖").markdown(response.output_text)
        st.session_state.messages.append(
            {
                'role': "ai",
                'content': response.output_text
            }
        )