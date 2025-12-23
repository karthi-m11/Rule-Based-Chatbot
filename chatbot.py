def chatbot():
    print("Chatbot: Hi there! I'm a simple chatbot.")
    print("Chatbot: You can type 'bye' anytime to exit.\n")

    while True:
        user_input = input("You: ").strip().lower()

        if user_input in ["hi", "hello", "hey", "yo"]:
            print("Chatbot: Hey! Nice to meet you. How's your day?")

        elif "how are you" in user_input or "how's it going" in user_input:
            print("Chatbot: I'm doing well, thanks! How about you?")

        elif "your name" in user_input or "who are you" in user_input:
            print("Chatbot: I am a friendly chatbot here to chat with you.")

        elif "help" in user_input or "what can you do" in user_input:
            print("Chatbot: I can chat with you, answer simple questions, and say goodbye!")

        elif "time" in user_input or "date" in user_input:
            print("Chatbot: I don't have a clock, but I'm always here for a conversation!")

        elif user_input in ["bye", "exit", "quit", "see you"]:
            print("Chatbot: Goodbye! Take care and see you soon 👋")
            break

        else:
            print("Chatbot: Hmm, I'm not sure how to respond to that. Can you try asking differently?")

if __name__ == "__main__":
    chatbot()
