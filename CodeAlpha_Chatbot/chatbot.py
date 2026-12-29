
# Basic Rule-Based Chatbot

print("Welcome to Python Chatbot!")
print("You can chat with me.")
print("Type 'bye' to exit.")

while True:
    user = input("\nYou: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I am fine. How are you?")

    elif user == "what is your name":
        print("Bot: I am a Python Chatbot.")

    elif user == "what can you do":
        print("Bot: I can answer simple questions.")

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand.")
