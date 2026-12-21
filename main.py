
import streamlit as st

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.utils.uuid import uuid7
from dotenv import load_dotenv

load_dotenv()


# Streamlit Configuration
st.set_page_config(
    page_title="AI Agent Chatbot",
    page_icon="🤖"
)


# Agent
@st.cache_resource
def create_my_agent():

    agent = create_agent(
        model="groq:openai/gpt-oss-120b",
        tools=[],
        checkpointer=InMemorySaver(),
    )

    return agent


agent = create_my_agent()


# Thread Configuration
if "config" not in st.session_state:

    st.session_state.config = {
        "configurable": {
            "thread_id": str(uuid7())
        }
    }


# UI
st.title("🤖 AI Agent LBot")
st.caption("Powered by LangChain + Groq")


# Display Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User Input
user_input = st.chat_input("Ask anything...")


if user_input:

    # User Message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)


    # Agent Response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            result = agent.invoke(
                {
                    "messages": [
                        {"role": "user", "content": user_input}
                    ]
                },
                config=st.session_state.config
            )

            response = result["messages"][-1].content

            st.markdown(response)


    # Save Response
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )


# Sidebar
with st.sidebar:

    st.title("Chat Settings")

    if st.button("➕ New Chat", use_container_width=True):

        st.session_state.config = {
            "configurable": {
                "thread_id": str(uuid7())
            }
        }

        st.session_state.messages = []

        st.rerun()
