import os
import streamlit as st
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

st.set_page_config(page_title="HF Chatbot", page_icon="🤖", layout="centered")
st.title("🤖 HuggingFace Chatbot")

with st.sidebar:
    st.header("Settings")
    max_tokens = st.slider("Max Tokens", 50, 1000, 300)
    temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1)

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

@st.cache_resource
def load_llm():
    llm = HuggingFaceEndpoint(
        repo_id="Qwen/Qwen3-Coder-Next",
        task="conversational",
        huggingfacehub_api_token=os.environ["HF_TOKEN"],
    )
    return llm

llm = load_llm()

model = ChatHuggingFace(
    llm=llm,
    max_tokens=max_tokens,
    temperature=temperature,
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    role = "user" if isinstance(msg, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(msg.content)

user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state.messages.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Generating response..."):
            response = model.invoke(st.session_state.messages)
            st.markdown(response.content)

    st.session_state.messages.append(AIMessage(content=response.content))