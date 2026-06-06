import random
from datetime import datetime

print("=" * 60)
print("🤖 SMART AI CHATBOT USING PYTHON")
print("=" * 60)

name = input("Enter your name: ").strip().title()
print(f"\nHello {name}! I'm your AI Chatbot.")
print("Type 'help' to see available commands.")
print("Type 'exit' to quit.\n")

chat_history = []

responses = {
    "hello": [
        "Hello! How can I help you today?",
        "Hi there! Nice to meet you.",
        "Hey! Hope you're having a great day."
    ],
    "how are you": [
        "I'm doing great! Thanks for asking.",
        "All systems are working perfectly.",
        "I'm always ready to help."
    ],
    "who are you": [
        "I am an AI Chatbot built using Python.",
        "I am your virtual assistant."
    ],
    "what is python": [
        "Python is a powerful and beginner-friendly programming language.",
        "Python is widely used in AI, Web Development, and Data Science."
    ],
    "what is ai": [
        "AI stands for Artificial Intelligence.",
        "AI enables machines to learn and make decisions."
    ]
}

while True:

    user_input = input(f"\n{name}: ").lower().strip()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    chat_history.append(f"[{timestamp}] {name}: {user_input}")

    if user_input == "exit":
        print("Bot: Goodbye! Have a wonderful day! 👋")

        with open("chat_history.txt", "w") as file:
            for line in chat_history:
                file.write(line + "\n")

        print("Chat history saved to chat_history.txt")
        break

    elif user_input == "help":
        print("""
Available Commands:
-------------------
hello
how are you
who are you
what is python
what is ai
time
date
history
calc
exit
        """)

    elif user_input == "time":
        print("Bot:", datetime.now().strftime("%H:%M:%S"))

    elif user_input == "date":
        print("Bot:", datetime.now().strftime("%d-%m-%Y"))

    elif user_input == "history":
        print("\n----- CHAT HISTORY -----")
        for msg in chat_history:
            print(msg)

    elif user_input == "calc":
        try:
            expression = input("Enter calculation (e.g. 10+5): ")
            result = eval(expression)
            print("Bot: Result =", result)
        except:
            print("Bot: Invalid expression.")

    elif any(word in user_input for word in ["happy", "good", "great"]):
        print("Bot: That's wonderful to hear! 😊")

    elif any(word in user_input for word in ["sad", "upset", "bad"]):
        print("Bot: I'm sorry to hear that. I hope things get better soon. ❤️")

    elif user_input in responses:
        reply = random.choice(responses[user_input])
        print("Bot:", reply)
        chat_history.append(f"[{timestamp}] Bot: {reply}")

    else:
        print("Bot: Sorry, I don't understand that yet. Try typing 'help'.")