# pip install google-genai python-dotenv
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

# Connect to Gemini
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Get user prompt
prompt = input("Enter your prompt: ")

# Generate AI response
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

# Display response in terminal
print("\n========== GEMINI RESPONSE ==========")
print(response.text)
print("====================================")
