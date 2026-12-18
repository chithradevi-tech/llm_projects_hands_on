import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL_NAME = "qwen3:4b"


SUMMARY_PROMPTS = {

    "short": """
Summarize the given text in 2 to 3 sentences.
Include only the most important information.
""",

    "medium": """
Summarize the given text in one short paragraph.
Include all important points.
Use simple and clear language.
""",

    "detailed": """
Create a detailed summary of the given text.
Organize the main ideas clearly.
Include important facts, explanations, and conclusions.
Do not introduce information that is not in the text.
"""
}


def estimate_tokens(text: str) -> int:

    # Approximate token estimation for demonstration.
    # This is not the exact Qwen tokenizer.
    return max(1, len(text) // 4)


def generate_summary(
    text: str,
    summary_length: str
) -> str:

    prompt = f"""
You are an expert text summarization assistant.

Instructions:
{SUMMARY_PROMPTS[summary_length]}

Important rules:
1. Summarize only the provided text.
2. Do not invent facts.
3. Preserve the original meaning.
4. Avoid unnecessary repetition.

Text to summarize:

{text}
"""

    payload = {

        "model": MODEL_NAME,

        "prompt": prompt,

        "stream": False,

        "options": {
            "temperature": 0.3
        }
    }

    try:

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        summary = result.get("response", "").strip()

        if not summary:
            raise Exception(
                "Ollama returned an empty summary."
            )

        return summary

    except requests.exceptions.ConnectionError:

        raise Exception(
            "Unable to connect to Ollama. "
            "Please make sure Ollama is running."
        )

    except requests.exceptions.Timeout:

        raise Exception(
            "Ollama request timed out."
        )

    except requests.exceptions.HTTPError as error:

        raise Exception(
            f"Ollama HTTP error: {str(error)}"
        )

    except requests.exceptions.RequestException as error:

        raise Exception(
            f"Ollama error: {str(error)}"
        )