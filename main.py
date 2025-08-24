import chatbot

if __name__ == "__main__":
    print("Hello! I am a virtual assistant. Write 'exit' to quit.")

    while True:
        user_message = input("You: ")
        if user_message.lower() == 'exit':
            print("Chatbot: Goodbye!")
            break

        response = chatbot.get_response(user_message)
        print("Chatbot:", response)