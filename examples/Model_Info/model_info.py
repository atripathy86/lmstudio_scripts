"""
Model info: get_context_length, get_load_config, get_info for all loaded models,
and list all downloaded models.
"""

import os
import lmstudio as lms
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from repo root .env (if present)
load_dotenv(dotenv_path=Path(__file__).resolve().parents[2] / ".env")

# Keep the file-default but allow an environment override
SERVER_API_HOST = os.environ.get("SERVER_API_HOST", "192.168.2.139:1234")
if SERVER_API_HOST.startswith("http://"):
    SERVER_API_HOST = SERVER_API_HOST[len("http://") :]
elif SERVER_API_HOST.startswith("https://"):
    SERVER_API_HOST = SERVER_API_HOST[len("https://") :]

# Configure the default client before any other SDK interactions
lms.configure_default_client(SERVER_API_HOST)


def main():
    print("=== Downloaded Models ===")
    downloaded_models = lms.list_downloaded_models()
    if not downloaded_models:
        print("No models downloaded.")
    for model in downloaded_models:
        print(f"- {model}")

    # --- ALTERNATIVE: Get info for ALL DOWNLOADED models ---
    # To get info for downloaded models instead of just loaded ones, you can 
    # iterate over `downloaded_models`. Note that calling `lms.llm()` on a 
    # downloaded model that isn't loaded will trigger a load.
    #
    # for model_desc in downloaded_models:
    #     model_identifier = getattr(model_desc, 'model_key', None)
    #     if not model_identifier: continue
    #     print(f"\nModel (Downloaded): {model_identifier}")
    #     try:
    #         model = lms.llm(model_identifier)
    #         print(f"  Context Length: {model.get_context_length()}")
    #         print(f"  Load Config:    {model.get_load_config()}")
    #         print(f"  Model Info:     {model.get_info()}")
    #     except Exception as e:
    #         print(f"  Could not retrieve info: {e}")
    # -------------------------------------------------------

    print("\n=== Loaded Models Info ===")
    loaded_models = lms.list_loaded_models()
    
    if not loaded_models:
        print("No models are currently loaded.")
        return

    for model_desc in loaded_models:
        # The model_desc from list_loaded_models() might be an object.
        # We need the identifier or path to access it via lms.llm()
        model_identifier = getattr(model_desc, 'identifier', None) or getattr(model_desc, 'path', None) or str(model_desc)
        
        print(f"\nModel: {model_identifier}")
        try:
            # Access the model instance to get detailed info
            # We use lms.llm(model_identifier) to get a handle to the loaded model
            model = lms.llm(model_identifier)
            
            print(f"  Context Length: {model.get_context_length()}")
            print(f"  Load Config:    {model.get_load_config()}")
            print(f"  Model Info:     {model.get_info()}")
            
        except Exception as e:
            print(f"  Could not retrieve full info for this model: {e}")


if __name__ == "__main__":
    main()
