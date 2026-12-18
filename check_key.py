import os
from pathlib import Path

from dotenv import load_dotenv

env_file = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=env_file)

api_key = os.getenv("LLM_API_KEY", "").strip()
if not api_key or api_key == "your_key_here":
    raise RuntimeError("Add your LLM_API_KEY to the project's local .env file.")
print("API key is available.")
