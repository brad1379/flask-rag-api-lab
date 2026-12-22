import requests

DEFAULT_MODEL_NAME = "llama3.2"
DEFAULT_BASE_URL = "http://localhost:11434"


class ModelClientError(Exception):
    """Raised when the local model service cannot return a usable answer."""


def generate_answer(prompt, model_name=DEFAULT_MODEL_NAME, base_url=DEFAULT_BASE_URL):
    """Send the prompt to a local Ollama model and return the generated answer."""
    if prompt.strip() == "":
        raise ModelClientError("Prompt must be a non-empty string.")

    # TODO: POST to {base_url}/api/generate.
    # TODO: Send model, prompt, and stream=False as JSON.
    try:
        response = requests.post(
            f"{base_url}/api/generate",
            json={
                "model": model_name,
                "prompt": prompt,
                "stream": False,
            },
            timeout=60,
        )
        response.raise_for_status()
        data = response.json()  
    except ValueError as error:
        raise ModelClientError(
            "Model returned invalid JSON"
        ) from error
    except Exception as exc:
        raise ModelClientError(
            "The local AI model service is unavailable."
        ) from exc

    answer = data.get("response", "").strip()

    if not answer:
        raise ModelClientError("Model returned a blank response.")

    return answer
