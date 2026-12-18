import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000/summarize"


st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="📝",
    layout="centered"
)


st.title("📝 AI Text Summarizer")

st.caption(
    "Powered by Ollama + Qwen3:4B + FastAPI"
)

st.divider()


with st.sidebar:

    st.header("LLM Information")

    st.write("**Model:** Qwen3:4B")
    st.write("**Runtime:** Ollama")
    st.write("**Backend:** FastAPI")
    st.write("**Frontend:** Streamlit")

    st.divider()

    st.info(
        "Maximum input: 12,000 characters"
    )


st.subheader("Enter Your Text")

input_text = st.text_area(
    "Paste your paragraph or document here",
    height=250,
    placeholder="Enter the text you want to summarize..."
)


character_count = len(input_text)

estimated_tokens = max(1, character_count // 4) if input_text else 0

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Characters",
        character_count
    )

with col2:

    st.metric(
        "Estimated Tokens",
        estimated_tokens
    )


st.subheader("Select Summary Length")

summary_length = st.selectbox(
    "Summary type",
    ["short", "medium", "detailed"],
    index=1
)


if st.button(
    "Generate Summary",
    use_container_width=True
):

    if len(input_text.strip()) < 20:

        st.warning(
            "Please enter at least 20 characters."
        )

    elif len(input_text) > 12000:

        st.error(
            "Maximum input length is 12,000 characters."
        )

    else:

        with st.spinner("Qwen3:4B is summarizing..."):

            try:

                response = requests.post(
                    API_URL,
                    json={
                        "text": input_text,
                        "summary_length": summary_length
                    },
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

                st.success("Summary generated successfully!")

                st.subheader("Generated Summary")

                st.write(result["summary"])

                st.divider()

                st.subheader("Summary Statistics")

                col1, col2 = st.columns(2)

                with col1:

                    st.metric(
                        "Original Characters",
                        result["original_characters"]
                    )

                with col2:

                    st.metric(
                        "Estimated Input Tokens",
                        result["estimated_tokens"]
                    )

                st.caption(
                    f"Model: {result['model']}"
                )

                st.download_button(
                    "Download Summary",
                    data=result["summary"],
                    file_name="summary.txt",
                    mime="text/plain",
                    use_container_width=True
                )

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

                st.error(
                    f"API Error: {str(error)}"
                )