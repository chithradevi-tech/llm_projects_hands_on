
import streamlit as st
import requests


# --------------------------------
# Configuration
# --------------------------------

API_URL = "http://127.0.0.1:8000/chat"


st.set_page_config(
    page_title="First LLM Application",
    page_icon="🤖",
    layout="centered"
)


# --------------------------------
# Application Header
# --------------------------------

st.title("🤖 First LLM Application")

st.caption(
    "Powered by Ollama + Qwen3:4B + FastAPI"
)


st.divider()


# --------------------------------
# Initialize Session State
# --------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []


# --------------------------------
# Sidebar
# --------------------------------

with st.sidebar:

    st.header("LLM Information")

    st.write("**Model:** Qwen3:4B")

    st.write("**Runtime:** Ollama")

    st.write("**Backend:** FastAPI")

    st.write("**Frontend:** Streamlit")

    st.divider()

    if st.button("Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()


# --------------------------------
# Display Chat History
# --------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# --------------------------------
# User Input
# --------------------------------

user_question = st.chat_input(
    "Ask anything..."
)


# --------------------------------
# Generate LLM Response
# --------------------------------

if user_question:

    # Display user question

    with st.chat_message("user"):

        st.markdown(user_question)


    # Store user message

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })


    # Generate assistant response

    with st.chat_message("assistant"):

        with st.spinner("Qwen3:4B is thinking..."):

            try:

                response = requests.post(
                    API_URL,
                    json={
                        "question": user_question
                    },
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

                answer = result["answer"]

                st.markdown(answer)


                # Store assistant response

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })


            except requests.exceptions.ConnectionError:

                error_message = (
                    "Unable to connect to FastAPI. "
                    "Please start the backend server."
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })


            except requests.exceptions.Timeout:

                error_message = (
                    "Request timed out. Please try again."
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })


            except requests.exceptions.RequestException as error:

                error_message = f"API Error: {str(error)}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })
