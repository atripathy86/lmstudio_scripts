# LM Studio Python SDK Examples

This repository contains example scripts for interacting with LM Studio using the Python SDK.

## Setup and Deployment

This project uses `uv` for fast Python environment management.

### 1. Install uv
If you don't have `uv` installed, follow the instructions at [astral.sh/uv](https://astral.sh/uv).

### 2. Create Virtual Environment
```bash
uv venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
uv pip install -r requirements.txt
```

### 4. Configure Environment
Create a `.env` file based on the provided `example.env`:
```bash
cp example.env .env
```
Edit `.env` and set `SERVER_API_HOST` to your LM Studio server address (default is `http://127.0.0.1:1234`).

## Script Descriptions

### Root
- **[hello_lms.py](hello_lms.py)**: Basic connection test to verify the LM Studio API is reachable.

### Agentic Flows
- **[agent_act_examples.py](examples/Agentic_Flows/agent_act_examples.py)**: Demonstrates agentic behavior and tool-calling capabilities.

### Basics
- **[cancelling_prediction_example.py](examples/Basics/cancelling_prediction_example.py)**: Shows how to programmatically cancel a running prediction.
- **[chat_streaming.py](examples/Basics/chat_streaming.py)**: Example of streaming chat responses in real-time.
- **[hello_lms_quick_chat.py](examples/Basics/hello_lms_quick_chat.py)**: A simple, quick-start chat interaction script.
- **[image_input_example.py](examples/Basics/image_input_example.py)**: Demonstrates using vision-capable models with image inputs.
- **[multi_turn_chatbot.py](examples/Basics/multi_turn_chatbot.py)**: A chatbot that maintains conversation history across multiple turns.
- **[parameters_example.py](examples/Basics/parameters_example.py)**: Shows how to configure inference parameters like temperature and max tokens.
- **[speculative_decoding.py](examples/Basics/speculative_decoding.py)**: Demonstrates speculative decoding for faster text generation.
- **[structured_response_jsonschema.py](examples/Basics/structured_response_jsonschema.py)**: Enforces structured JSON output using JSON Schema.
- **[structured_response_pydantic.py](examples/Basics/structured_response_pydantic.py)**: Enforces structured JSON output using Pydantic models.
- **[text_completion_terminal_sim.py](examples/Basics/text_completion_terminal_sim.py)**: A terminal-based simulation of text completion.
- **[working_with_chats_examples.py](examples/Basics/working_with_chats_examples.py)**: Advanced examples for managing and manipulating chat objects.

### Manage Models
- **[list_downloaded_models.py](examples/Manage_Models/list_downloaded_models.py)**: Lists all models currently downloaded to your local machine.
- **[list_loaded_models.py](examples/Manage_Models/list_loaded_models.py)**: Lists models that are currently loaded into memory.
- **[load_and_access_models.py](examples/Manage_Models/load_and_access_models.py)**: Demonstrates loading, accessing, and unloading models programmatically.

### Model Info
- **[model_info.py](examples/Model_Info/model_info.py)**: Retrieves context length, load configuration, and general info for loaded models.

### Text Embedding
- **[embeddings_example.py](examples/Text_Embedding/embeddings_example.py)**: Shows how to generate vector embeddings from text.

### Tokenization
- **[tokenization_example.py](examples/Tokenization/tokenization_example.py)**: Demonstrates how to tokenize text and count tokens for a specific model.
