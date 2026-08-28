import os
import sys

# Ensure UTF-8 output on Windows console
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

from dotenv import load_dotenv
from google import genai

# Load environment variables from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("[ERROR] GEMINI_API_KEY environment variable is missing.")
    print("Please create a .env file in the project directory with:")
    print("GEMINI_API_KEY=your_actual_api_key_here")
    exit(1)

print("[INFO] API key detected. Initializing Gemini client...")

try:
    # Initialize Google GenAI client
    client = genai.Client(api_key=api_key)

    # Test request with Gemini 3.6 Flash model
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents="Respond with 'Connection successful!' and a 1-sentence movie recommendation.",
    )

    print("\n[SUCCESS] Connection Successful!")
    print(f"Gemini Output: {response.text.strip()}")

except Exception as e:
    print(f"\n[FAILED] Connection Failed: {e}")

