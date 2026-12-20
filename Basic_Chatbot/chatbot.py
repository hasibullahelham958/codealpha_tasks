import random

def chatbot():
    responses = {
        "hello": ["Hello! How are you?", "Hi there!", "Hey! Nice to meet you."],
        "how are you": ["I'm doing great! Thanks for asking.", "I'm fine. How about you?"],
        "name": ["I'm CodeAlpha Bot, your Python chatbot!"],
        "help": ["You can say hello, ask my name, or ask how I am."],
        "bye": ["Goodbye! Have a great day!", "See you again!"]
    }

    print("================================")
    print(" Welcome to CodeAlpha Chatbot!")
    print(" Type 'bye' to end the conversation.")
    print("================================")

    while True:
        user_input = input("\nYou: ").lower().strip()

        if user_input == "bye":
            print("Bot:", random.choice(responses["bye"]))
            break

        elif "hello" in user_input or "hi" in user_input:
            print("Bot:", random.choice(responses["hello"]))

        elif "how are you" in user_input:
            print("Bot:", random.choice(responses["how are you"]))

        elif "name" in user_input:
            print("Bot:", random.choice(responses["name"]))

        elif "help" in user_input:
            print("Bot:", random.choice(responses["help"]))

        else:
            print("Bot: Sorry, I don't understand that. Type 'help' to see what I can do.")


chatbot()
