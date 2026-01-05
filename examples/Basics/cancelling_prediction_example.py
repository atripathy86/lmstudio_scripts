"""
Cancelling a streaming prediction example.
This demonstrates calling `prediction_stream.cancel()` based on a condition.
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
    prediction_stream = model.respond_stream("What is the meaning of life?")
    cancelled = False
    for fragment in prediction_stream:
        print(fragment.content, end="", flush=True)
        # Placeholder: insert your cancellation condition here
        # e.g., if fragment.content.endswith("."):
        #    cancelled = True
        #    prediction_stream.cancel()
    if not cancelled:
        print("\nFull result:", prediction_stream.result())


if __name__ == "__main__":
    main()
