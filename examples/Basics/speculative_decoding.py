"""
Speculative decoding example: use a draft model to speed up generation.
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
    main_model_key = "qwen2.5-7b-instruct"
    draft_model_key = "qwen2.5-0.5b-instruct"

    model = lms.llm(main_model_key)
    result = model.respond(
        "What are the prime numbers between 0 and 100?",
        config={
            "draftModel": draft_model_key,
        },
    )

    print(result)
    stats = result.stats
    print(
        f"Accepted {stats.accepted_draft_tokens_count}/{stats.predicted_tokens_count} tokens"
    )


if __name__ == "__main__":
    main()
