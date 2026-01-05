"""
Set inference and load-time parameters examples.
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
    # Inference-time config
    result = model.respond(
        "What is LM Studio?",
        config={
            "temperature": 0.6,
            "maxTokens": 50,
        },
    )
    print(result)

    # Load-time config (context length, GPU ratio)
    model_custom = lms.llm(
        "qwen2.5-7b-instruct", config={"contextLength": 8192, "gpu": {"ratio": 0.5}}
    )
    print("Loaded model with custom config")


if __name__ == "__main__":
    main()
