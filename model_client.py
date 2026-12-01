import requests


def ask_model(instructions, observation):
    response = requests.post(
        "http://127.0.0.1:11434/api/chat",
        json={
            "model": "gemma3:1b",
            "messages": [
                {"role": "system", "content": instructions},
                {"role": "user", "content": observation},
            ],
            "stream": False,
            "options": {"temperature": 0, "num_predict": 100},
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["message"]["content"].strip()


if __name__ == "__main__":
    print(ask_model(
        "Write one sentence for Beau's owner using the supplied facts.",
        "Beau's average movement was 23.61 pixels. "
        "The detector classified it as below the alert threshold.",
    ))