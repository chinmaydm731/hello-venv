from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

chat = client.chats.create(model="gemini-3.5-flash-lite")

print("Chatbot ready. Type 'quit' to exit.")

while True:
    user_text = input("You: ")
    if user_text.lower() == "quit":
        print("Bye!")
        break
    reply = chat.send_message(user_text)
    print("AI:", reply.text)