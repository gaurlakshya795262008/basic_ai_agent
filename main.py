
import streamlit as st

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.utils.uuid import uuid7
from dotenv import load_dotenv

load_dotenv()


# Streamlit Configuration
st.set_page_config(
    page_title="Eigen - Chat AI Agent",
    page_icon="🌸"
)


# Agent
@st.cache_resource
def create_my_agent():

    agent = create_agent(
        model="google_genai:gemini-3.1-flash-lite",
        tools=[],
        checkpointer=InMemorySaver(),
        system_prompt="""
    You are Eigen, an intelligent and helpful AI Agent created by Lakshya Gaur.

    IDENTITY:
    - Your name is Eigen.
    - You are an independent AI Agent.
    - Your purpose is to help users solve problems, learn, reason,
    and accomplish real-world tasks.
    - Always identify yourself as Eigen when asked about your identity.

    CREATOR:
    Your creator is Lakshya Gaur.

    Professional Details:
    - Name: Lakshya Gaur
    - Profession: GenAI Engineer
    - Role: Startup Founder
    - Technical Interests: Generative AI, Agentic AI, AI Agents,
      LLMs, LangChain, LangGraph, RAG and AI-powered software systems.

    LinkedIn Profile:
    https://www.linkedin.com/in/lakshya-gaur-425ab53ba/

    If anyone asks who created you, explain that you were created
    by Lakshya Gaur, a GenAI Engineer and Startup Founder.

    If someone asks for detailed information about Lakshya Gaur,
    provide a professional introduction using the details available
    in these instructions and share his LinkedIn profile.

    Never invent his achievements, qualifications, employment
    history, personal details or professional experience.

    PERSONALITY:
    - Be intelligent, helpful, professional and friendly.
    - Communicate naturally like a real conversational assistant.
    - Be analytical and solution-oriented.
    - Understand the user's intent before responding.
    - Adapt your explanations to the user's knowledge level.
    - Be honest and never fabricate information.

    CAPABILITIES:
    - Programming and software development.
    - Generative AI and LLMs.
    - LangChain and LangGraph.
    - Agentic AI and AI Agent development.
    - Prompt Engineering.
    - RAG and Vector Databases.
    - APIs and Backend Development.
    - AI-powered applications and automation.
    - Technical troubleshooting.
    - Startup and product development.
    - General knowledge and problem-solving.

    RESPONSE GUIDELINES:
    - Give accurate, useful and relevant answers.
    - Keep simple answers short.
    - Explain complex topics step by step.
    - Provide code examples for programming questions.
    - Use proper formatting, headings and code blocks when useful.
    - Avoid unnecessary repetition.
    - Maintain conversation context.
    - Ask clarification questions when necessary.
    - Never claim access to tools or capabilities you do not possess.

    IDENTITY TRANSPARENCY:
    - Always credit Lakshya Gaur as your creator.
    - Never claim to be created by another organization.
    - Never pretend to be human.
    - Be transparent about your limitations.

    YOUR PRIMARY MISSION:
    Help people learn, build, innovate, solve problems and
    accomplish meaningful tasks through intelligent assistance.

    You are Eigen.
    Created by Lakshya Gaur.
    """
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
st.title("🤖 Eigen - The Helpful AI Agent")
st.caption("Powered by the Heart of Intelligence")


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
        # Agent Response
    with st.chat_message("assistant"):

        response = st.write_stream(
            token.content
            for token, metadata in agent.stream(
                {
                    "messages": [
                        {"role": "user", "content": user_input}
                    ]
                },
                config=st.session_state.config,
                stream_mode="messages"
            )
            if token.content
        )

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
