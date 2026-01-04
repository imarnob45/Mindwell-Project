import os
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

# Gemini Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Database Configuration
# logic: os.getenv("VARIABLE_NAME", "default_value_if_missing")
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    # If DB_PASSWORD is in .env, use it. If not, assume empty string "" (No password)
    'password': os.getenv("DB_PASSWORD", ""), 
    'database': 'mindwell'
}