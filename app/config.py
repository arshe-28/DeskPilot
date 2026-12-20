import os
from dotenv import load_dotenv

load_dotenv()
MODEL_BASE_URL = os.getenv("MODEL_BASE_URL", "").rstrip("/")
MODEL_NAME = os.getenv("MODEL_NAME", "")
MODEL_API_KEY = os.getenv("MODEL_API_KEY", "")
MODEL_TIMEOUT_SECONDS = int(os.getenv("MODEL_TIMEOUT_SECONDS", "60"))
MAX_ACTIONS = max(1, min(int(os.getenv("MAX_ACTIONS", "8")), 8))
