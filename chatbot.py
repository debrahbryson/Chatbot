import json
import random
import os

MEMORY_FILE = "bot_memory.json"

# Load memory
if os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "r") as f:
        memory = json.load(f)
else:
    memory = {
        "hello": ["Hi!", "Hello!", "Hey there! 👋"],
        "how are you": ["I'm fine 😊", "Doing great!", "All systems running ⚙️"],
        "your name": ["I'm a Python chatbot 🤖"],
        "bye": ["Goodbye 👋", "See you later!", "Bye!"]
    }

def save_memory():
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

def clean_text(text):
    return text.lower().strip()

def find_response(user_input):
    for key in memory:
        if key in user_input:
            return random.choice(memory[key])
    return None

def learn(user_input):
    print("🤖 I don't know how to respond to that.")
    response = input("Teach me what to say: ")
    memory[user_input] = [response]
    save_memory()
    return "Got it! I learned something new 🧠✨"

def chatbot():
    print("🤖 Python AI Chatbot (type 'exit' to quit)")
    print("-" * 40)

    while True:
        user_input = input("You: ")
        cleaned = clean_text(user_input)

        if cleaned == "exit":
            print("🤖 Bye! 👋")
            break

        response = find_response(cleaned)

        if response:
            print("🤖:", response)
        else:
            print("🤖:", learn(cleaned))

if __name__ == "__main__":
    chatbot()
