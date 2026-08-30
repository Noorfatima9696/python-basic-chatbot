# ==========================================
#          BASIC CHATBOT PROJECT
# ==========================================

def show_welcome():
    print("\n" + "=" * 50)
    print("        🤖 WELCOME TO PYTHON CHATBOT")
    print("=" * 50)
    print("Type 'help' to see available commands.")
    print("Type 'bye' to exit the chatbot.")
    print("=" * 50)


def show_help():
    print("\n📌 Available Commands:")
    print("1. hello")
    print("2. hi")
    print("3. how are you")
    print("4. what is your name")
    print("5. what can you do")
    print("6. thank you")
    print("7. help")
    print("8. bye")


def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    if user_input == "hello":
        return "Hi! Nice to meet you. 👋"

    elif user_input == "hi":
        return "Hello! How can I help you?"

    elif user_input == "how are you":
        return "I'm fine, thanks! 😊"

    elif user_input == "what is your name":
        return "My name is Python Bot."

    elif user_input == "what can you do":
        return "I can answer simple questions using predefined rules."

    elif user_input == "thank you":
        return "You're welcome! 😄"

    elif user_input == "help":
        show_help()
        return ""

    elif user_input == "bye":
        return "Goodbye! Have a great day! 👋"

    else:
        return "Sorry, I don't understand that. Type 'help' for commands."


def start_chatbot():
    show_welcome()

    while True:
        user_input = input("\nYou: ")

        response = chatbot_response(user_input)

        if response:
            print("Bot:", response)

        if user_input.lower().strip() == "bye":
            break


# Program starts here
if __name__ == "__main__":
    start_chatbot()