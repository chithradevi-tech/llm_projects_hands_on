import requests


OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL_NAME = "qwen3:4b"


def generate_response(question: str) -> str:

    payload = {
        "model": MODEL_NAME,
        "prompt": question,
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

        answer = result.get("response", "")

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

        raise Exception(
            f"Ollama HTTP error: {str(error)}"
        )

    except requests.exceptions.RequestException as error:

        raise Exception(
            f"Ollama connection error: {str(error)}"
        )