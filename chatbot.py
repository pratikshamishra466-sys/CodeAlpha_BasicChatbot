print("=" * 50)
print("🤖 Welcome to Pratiksha AI ChatBot")
print("💬 Type 'bye' to exit the chat")
print("=" * 50)

while True:
    user = input("\nYou: ").lower().strip()

    if user in ["hello", "hi", "hii", "hey", "hy"]:
        print("Bot: Hello! Nice to meet you. 😊")

    elif user in ["how are you", "how are u"]:
        print("Bot: I'm doing great. Thanks for asking! 😊")

    elif user in ["your name", "what is your name"]:
        print("Bot: My name is Pratiksha AI ChatBot.")

    elif user in ["who made you", "who created you"]:
        print("Bot: I was developed by Pratiksha Mishra.")

    elif user in ["help", "commands"]:
        print("Bot: Available commands:")
        print("- hello")
        print("- how are you")
        print("- your name")
        print("- who made you")
        print("- thanks")
        print("- good morning")
        print("- bye")

    elif user in ["thank you", "thanks"]:
        print("Bot: You're welcome! 😊")

    elif user == "good morning":
        print("Bot: Good Morning! Have a wonderful day. ☀️")

    elif user == "good afternoon":
        print("Bot: Good Afternoon! 😊")

    elif user == "good evening":
        print("Bot: Good Evening! 🌙")

    elif user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day. 👋")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
        print("Bot: Type 'help' to see available commands.")