def main():
    print("Chatbot: Type a message and I will reply. Type exit to quit.")
    while True:
        text = input("You: ").strip().lower()
        if text in {"exit", "quit"}:
            print("Chatbot: Goodbye!")
            break
        if "hello" in text or "hi" in text:
            print("Chatbot: Hello there!")
        elif "help" in text:
            print("Chatbot: I can chat about the weather, programming, or hobbies.")
        else:
            print("Chatbot: That sounds interesting.")

if __name__ == "__main__":
    main()
