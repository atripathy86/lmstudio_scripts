"""
Load and access models example.
Shows how to load, access, and unload models from memory.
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
    print("Get current model:")
    model = lms.llm()
    print(f"Current model: {model}")

    print("\nGet specific model (loads if not already loaded):")
    model = lms.llm("qwen/qwen3-4b-2507")
    print(f"Model: {model}")

    print("\nLoad new instance of a model:")
    client = lms.get_default_client()
    model = client.llm.load_new_instance("qwen/qwen3-4b-2507")
    another_model = client.llm.load_new_instance(
        "qwen/qwen3-4b-2507", "my-second-model"
    )
    print(f"First model: {model}")
    print(f"Second model: {another_model}")

    print("\nLoad model with TTL (time to live):")
    model = lms.llm("qwen/qwen3-4b-2507", ttl=3600)
    print(f"Model with TTL: {model}")

    print("\nUnload model from memory:")
    model.unload()
    print("Model unloaded")


if __name__ == "__main__":
    main()
