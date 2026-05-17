import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"


def call_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
        data = response.json()
        return data.get("response", "")
    except requests.exceptions.ConnectionError:
        return "Error: Could not connect to Ollama. Make sure Ollama is running at http://localhost:11434."
    except requests.exceptions.Timeout:
        return "Error: Ollama took too long to respond. Try again with a smaller task."
    except requests.exceptions.RequestException as error:
        return f"Error calling Ollama: {error}"
    except ValueError:
        return "Error: Ollama returned an invalid JSON response."
