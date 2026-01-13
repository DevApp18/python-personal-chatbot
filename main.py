# python personal chatbot

import datetime
import time

name = input("Hello, Enter your name: ")

presentHour = datetime.datetime.now().hour

if 5<=presentHour<11:
    print("Good morning, ",name)
elif 11<= presentHour <17:
    print("Good afternoon, ",name)
elif 17 <= presentHour <20:
    print("Good evening, ",name)
else:
    print("Good night, ",name)

print("Namaste! Welcome to rule based chatbot")
print("You can ask basic question, Type 'bye' to exit from chatbot")


# Chatbot memory creation using dictionary
responses = {
    "hello":"Hi, Welcome. How can i help you?",
    "how are you": "I am fine. Thank you",
    "who are you": "I am smart AI Chatbot",
    "what is your name": "I am your personal Python chatbot",
    "what can you do": "I can chat with you, answer questions, and help track simple info.",
    "thank you": "You're welcome!",
    "help": "I can answer your questions or chat with you.",
    "how old are you": "I don't have an age, I am a Python program.",
    "what is python": "Python is a programming language used for many purposes.",
    "what is your favorite language": "I love Python, of course!",
    "tell me a joke": "Why did the programmer go broke? Because he used up all his cache!"
}

# response function
def getResponseOfBot(userInput):
    userQuery = userInput.lower()
    for key in responses:
        if key in userQuery:
            time.sleep(1)
            return responses[key]
        else:
            if "bye" in userQuery.lower():
                time.sleep(1)
                return "Goodbye! Have a great day!"
            
    return "No Information! Still in learnng mode"



while True:

    # take user input
    userInput = input("Please ask your question: ")

    # call response function
    reply = getResponseOfBot(userInput)
    print("Bot Response: ",reply)

    if "bye" in userInput.lower():
        break