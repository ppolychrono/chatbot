import streamlit as st 

st.set_page_config(
    page_title="OPENAI HUB",
    page_icon="images/openai.png",
    layout="wide"
)

st.logo("images/logo.png")
st.title("OPENAI Hub")
st.markdown("""
welcome to the **OPENAI Hub!** This multipage Streamlit application demonstrates the power of Chat GPT
using the new LLM SDK.

***Navigate from the sidebar to explore:***
**Chatbot:**A conversational AI with memory and session state.
**File Q&A:** Upload documents or data files, ask questions, and even generate charts dynamically!
**Image Generator:** Turn your textual prompts into stunning images.
**Settings:** Configure your API key and choose the Gemmini models for different tasks.

### Steup Instructions:
1. Go to the **Settings** page to verify or enter your OPENAI API KEY.
2. Ensure you have your 'OPENAI_API_KEY' set in '.streamlit/secret.toml'.

Let's explore the power of OPENAI!
""")
#Initialize session state for models if not exist
if "chat_model" not in st.session_state:
    st.session_state.chat_model =  "gpt-4.1"
if "vision_model" not in st.session_state:
    st.session_state.vision_model = "gpt-4.1"
if "image_model" not in st.session_state:
    st.session_state.image_model = "gpt-image-2.6-flare"


