print("🤖 AI Chatbot")
print("Type 'exit' to end the chat.\n")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi" or user == "hey":
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I am doing great! Thanks for asking.")

    elif user == "what is your name":
        print("Bot: My name is DecodeBot.")

    elif user == "who created you":
        print("Bot: I was created using Python and rule-based logic.")

    elif user == "what can you do":
        print("Bot: I can answer simple predefined questions.")

    elif user == "bye" or user == "exit":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")