# streamlit run chatbot_UI.py -> command to run the streamlit app

import streamlit as st
from dotenv import load_dotenv

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage
)

# Load environment variables
load_dotenv()

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Funny AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }

    .title {
        text-align: center;
        font-size: 40px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #9ca3af;
        margin-bottom: 30px;
    }

    .stChatMessage {
        border-radius: 12px;
    }

    [data-testid="stSidebar"] {
        background-color: #161b22;
    }
</style>
""", unsafe_allow_html=True)


# -----------------------------
# Header
# -----------------------------
st.markdown(
    '<div class="title">🤖 Funny AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Powered by Mistral + LangChain</div>',
    unsafe_allow_html=True
)


# -----------------------------
# Initialize Model
# -----------------------------
@st.cache_resource
def load_model():

    return ChatMistralAI(
        model="mistral-small-latest",
        temperature=0.4,
        max_output_tokens=512
    )


model = load_model()


# -----------------------------
# Initialize Chat History
# -----------------------------
if "messages" not in st.session_state:

    st.session_state.messages = [
        SystemMessage(
            content="You are a funny AI assistant."
        )
    ]


# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.title("⚙️ Settings")

    st.write("### About")

    st.info(
        """
        This chatbot uses:

        • 🧠 Mistral AI  
        • 🔗 LangChain  
        • 🎨 Streamlit  

        The conversation history is maintained
        during the current session.
        """
    )

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = [
            SystemMessage(
                content="You are a funny AI assistant."
            )
        ]

        st.rerun()


# -----------------------------
# Display Previous Messages
# -----------------------------
for message in st.session_state.messages:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.markdown(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):
            st.markdown(message.content)


# -----------------------------
# Chat Input
# -----------------------------
prompt = st.chat_input("Ask me anything...")

if prompt:

    # Add user message
    human_message = HumanMessage(content=prompt)

    st.session_state.messages.append(human_message)

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("Thinking... 🤔"):

            response = model.invoke(
                st.session_state.messages
            )

            answer = response.content

            st.markdown(answer)

    # Save AI response
    st.session_state.messages.append(
        AIMessage(content=answer)
    )