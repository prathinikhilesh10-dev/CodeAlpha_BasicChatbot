def chat(user_input):
    message = user_input.lower().strip()
    if "hello" in message or "hi" in message or "hey" in message:
        return "Hi!"
    elif "how are you" in message:
        return "I'm fine, thanks!"
    elif "bye" in message or "goodbye" in message:
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."
while True:
    user_message = input("You: ")
    reply= chat(user_message)
    print(f"Chatbot: {reply}")
    if "bye" in user_message.lower().strip() or "goodbye" in user_message.lower().strip():
        break
