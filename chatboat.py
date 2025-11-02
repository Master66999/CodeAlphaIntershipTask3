

def chatbot_response(user_input):
    
    user_input = user_input.lower()

    if user_input in ["hello", "hi", "hey"]:
        return "Hi there!"
    elif user_input in ["how are you", "how are you doing"]:
        return "I'm fine, thanks for asking! How about you?"
    elif user_input in ["bye", "goodbye", "see you"]:
        return "Goodbye! Have a great day! "
    elif user_input in ["what is your name", "who are you"]:
        return "I'm a simple rule-based chatbot created in Python!"
    else:
        return "Sorry, I don't understand that yet."

def main():
    print(" Chatbot: Hello! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["bye", "goodbye", "exit"]:
            print(" Chatbot: Goodbye! ")
            break
        response = chatbot_response(user_input)
        print(" Chatbot:", response)
if __name__ == "__main__":
    main()
