import os
from google import genai
from dotenv import load_dotenv

# load .env file
load_dotenv()

# read API key safely
API_KEY = os.getenv("GEMINI_API_KEY")

# set environment variable
os.environ["GEMINI_API_KEY"] = API_KEY

# client
client = genai.Client()

# Manual memory array
chat_history = []

print("System: Chatbot started. Type exit to quit.\n")

while True:

    try:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("System: Chat ended.")
            break

        if not user_input.strip():
            print("Empty message not allowed.")
            continue

        # append user input
        chat_history.append({
            "role": "user",
            "parts": [{"text": user_input}]
        })

        # send full history every time
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=chat_history
        )

        ai_reply = response.text

        # append AI response
        chat_history.append({
            "role": "model",
            "parts": [{"text": ai_reply}]
        })

        print("\nAI:", ai_reply, "\n")

    except Exception as e:
        print("Error:", e)