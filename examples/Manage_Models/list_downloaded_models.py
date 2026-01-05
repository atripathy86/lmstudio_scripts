"""
List downloaded models example.
Shows how to iterate through locally available models.
"""

import os
import lmstudio as lms
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).resolve().parents[2] / ".env")

SERVER_API_HOST = os.environ.get("SERVER_API_HOST", "192.168.2.139:1234")
if SERVER_API_HOST.startswith("http://"):
    SERVER_API_HOST = SERVER_API_HOST[len("http://") :]
elif SERVER_API_HOST.startswith("https://"):
    SERVER_API_HOST = SERVER_API_HOST[len("https://") :]

lms.configure_default_client(SERVER_API_HOST)


def main():
    print("Downloaded models:")
    downloaded = lms.list_downloaded_models()
    for model in downloaded:
        print(model)

    print("\nLLM-only models:")
    llm_only = lms.list_downloaded_models("llm")
    for model in llm_only:
        print(model)

    print("\nEmbedding-only models:")
    embedding_only = lms.list_downloaded_models("embedding")
    for model in embedding_only:
        print(model)


if __name__ == "__main__":
    main()
