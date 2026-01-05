"""
Use `llm.complete()` to simulate a terminal.
"""

from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from repo root .env (if present)
load_dotenv(dotenv_path=Path(__file__).resolve().parents[1] / ".env")

import os
import lmstudio as lms

# Keep the file-default but allow an environment override
SERVER_API_HOST = os.environ.get("SERVER_API_HOST", "192.168.2.139:1234")
if SERVER_API_HOST.startswith("http://"):
    SERVER_API_HOST = SERVER_API_HOST[len("http://") :]
elif SERVER_API_HOST.startswith("https://"):
    SERVER_API_HOST = SERVER_API_HOST[len("https://") :]

# Configure the default client before any other SDK interactions
lms.configure_default_client(SERVER_API_HOST)


def main():
    model = lms.llm()
    console_history = []

    while True:
        try:
            user_command = input("$ ")
        except EOFError:
            print()
            break
        if user_command.strip() == "exit":
            break
        console_history.append(f"$ {user_command}")
        history_prompt = "\n".join(console_history)
        prediction_stream = model.complete_stream(
            history_prompt,
            config={"stopStrings": ["$"]},
        )
        for fragment in prediction_stream:
            print(fragment.content, end="", flush=True)
        print()
        console_history.append(prediction_stream.result().content)


if __name__ == "__main__":
    main()
