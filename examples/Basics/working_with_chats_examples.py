"""
Examples of different ways to provide chat input to the SDK.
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
    llm = lms.llm()

    # Option 1: single string
    prediction = llm.respond("What is the meaning of life?")
    print(prediction)

    # Option 2: Chat helper class
    chat = lms.Chat("You are a resident AI philosopher.")
    chat.add_user_message("What is the meaning of life?")
    prediction2 = llm.respond(chat)
    print(prediction2)

    # Option 3: history JSON string (Chat.from_history accepts JSON string)
    history_json = '{"messages": [{"role": "system", "content": "You are a resident AI philosopher."}, {"role": "user", "content": "What is the meaning of life?"}]}'
    chat_from_history = lms.Chat.from_history(history_json)
    prediction3 = llm.respond(chat_from_history)
    print(prediction3)


if __name__ == "__main__":
    main()
