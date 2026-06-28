

import os
from google import genai

# API key
os.environ["GEMINI_API_KEY"] = "AQ.Ab8RN6L8FIG2EKD0TdBm97AJlzIHCw9SJojvC7o_ssphflM_Kw"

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

        # append model response
        chat_history.append({
            "role": "model",
            "parts": [{"text": ai_reply}]
        })

        print("\nAI:", ai_reply, "\n")

    except Exception as e:
        print("Error:", e)