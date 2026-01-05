"""
Pass an image to a VLM (vision-language model) and ask for a description.
Update `image_path` before running.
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
    image_path = "/path/to/image.jpg"  # <- Update this path
    image_handle = lms.prepare_image(image_path)
    model = lms.llm("qwen2-vl-2b-instruct")
    chat = lms.Chat()
    chat.add_user_message("Describe this image please", images=[image_handle])
    prediction = model.respond(chat)
    print(prediction)


if __name__ == "__main__":
    main()
