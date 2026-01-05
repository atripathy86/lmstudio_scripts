"""
List loaded models example.
Shows how to query which models are currently loaded in memory.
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
    print("All loaded models:")
    all_loaded_models = lms.list_loaded_models()
    print(all_loaded_models)

    print("\nLLM-only models:")
    llm_only = lms.list_loaded_models("llm")
    print(llm_only)

    print("\nEmbedding-only models:")
    embedding_only = lms.py("embedding")
    print(embedding_only)


if __name__ == "__main__":
    main()
