# Simple Rule-Based Chatbot

print("Bot: Hi! I'm a simple chatbot.")

while True:
    user_input = input("You: ").lower()

    if "bye" in user_input:
        print("Bot: Goodbye! Have a nice day.")
        break

    elif "hi" in user_input or "hello" in user_input:
        print("Bot: Hello there! How can I help you?")

    elif "how are you" in user_input:
        print("Bot: I'm doing great, thanks for asking!")

    elif "your name" in user_input:
        print("Bot: My name is Botty.")

    elif "help" in user_input:
        print("Bot: I can chat about greetings, my name, or just say bye to exit.")

    elif "thank" in user_input:
        print("Bot: You're welcome!")

    else:
        print("Bot: Sorry, I don't understand that.")