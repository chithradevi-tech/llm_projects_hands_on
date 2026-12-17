import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3:4b"


SYSTEM_PROMPT = """
You are a helpful AI assistant.

Follow these instructions:
1. Answer clearly and correctly.
2. Use simple language.
3. Remember the conversation context provided in the messages.
4. If the user asks a question about previous messages,
   use the available conversation history.
5. If you do not know an answer, say so honestly.
"""


def generate_response(messages: list) -> str:

    conversation = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    for message in messages:
        conversation.append({
            "role": message.role,
            "content": message.content
        })

    payload = {
        "model": MODEL_NAME,
        "messages": conversation,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        answer = result.get("message", {}).get("content", "")

        if not answer:
            raise Exception("Ollama returned an empty response.")

        return answer.strip()

    except requests.exceptions.ConnectionError:
        raise Exception(
            "Unable to connect to Ollama. "
            "Please make sure Ollama is running."
        )

    except requests.exceptions.Timeout:
        raise Exception(
            "Ollama request timed out. Please try again."
        )

    except requests.exceptions.HTTPError as error:
        raise Exception(f"Ollama HTTP error: {str(error)}")

    except requests.exceptions.RequestException as error:
        raise Exception(f"Ollama error: {str(error)}")