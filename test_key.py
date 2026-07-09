from dotenv import load_dotenv
import os  

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if api_key:
    print(f"API Key loaded! Starts with: {api_key[:7]}...")
else:
    print("No key found — check your .env file.")