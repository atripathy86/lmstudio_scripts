"""
Structured response using Pydantic model as schema.
Requires `pydantic` to be installed.
"""

from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from repo root .env (if present)
load_dotenv(dotenv_path=Path(__file__).resolve().parents[1] / ".env")

import os
from pydantic import BaseModel
import lmstudio as lms

# Keep the file-default but allow an environment override
SERVER_API_HOST = os.environ.get("SERVER_API_HOST", "192.168.2.139:1234")
if SERVER_API_HOST.startswith("http://"):
    SERVER_API_HOST = SERVER_API_HOST[len("http://") :]
elif SERVER_API_HOST.startswith("https://"):
    SERVER_API_HOST = SERVER_API_HOST[len("https://") :]

# Configure the default client before any other SDK interactions
lms.configure_default_client(SERVER_API_HOST)


class BookSchema(BaseModel):
    title: str
    author: str
    year: int


def main():
    model = lms.llm()
    result = model.respond("Tell me about The Hobbit", response_format=BookSchema)
    book = result.parsed
    print(book)


if __name__ == "__main__":
    main()
