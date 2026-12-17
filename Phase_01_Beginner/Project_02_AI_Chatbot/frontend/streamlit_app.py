import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000/chat"


st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)


st.title("🤖 AI Chatbot")

st.caption("Powered by Ollama + Qwen3:4B + FastAPI")

st.divider()


# Initialize conversation memory
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
with st.sidebar:

    st.header("LLM Information")

    st.write("**Model:** Qwen3:4B")
    st.write("**Runtime:** Ollama")
    st.write("**Backend:** FastAPI")
    st.write("**Frontend:** Streamlit")

    st.divider()

    st.write("**Conversation Messages:**")
    st.write(len(st.session_state.messages))

    if st.button("Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()


# Display conversation history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# User input
user_question = st.chat_input("Ask anything...")


if user_question:

    # Add user message to conversation history
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    # Display user message
    with st.chat_message("user"):

        st.markdown(user_question)


    # Send complete conversation history to FastAPI
    with st.chat_message("assistant"):

        with st.spinner("Qwen3:4B is thinking..."):

            try:

                response = requests.post(
                    API_URL,
                    json={
                        "messages": st.session_state.messages
                    },
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

                answer = result["answer"]

                st.markdown(answer)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })


            except requests.exceptions.ConnectionError:

                st.error(
                    "Unable to connect to FastAPI. "
                    "Please start the backend server."
                )


            except requests.exceptions.Timeout:

                st.error(
                    "Request timed out. Please try again."
                )


            except requests.exceptions.RequestException as error:

                st.error(f"API Error: {str(error)}")

            except (KeyError, ValueError):

                st.error("Invalid response received from the backend.")