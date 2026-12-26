responses = {
    "hello": "Hi! Welcome to our cafe. How can I help you today?",
    "timing": "We are open from 10 AM to 10 PM.",
    "menu": "Coffee, shakes, sandwiches, pizza and desserts.",
    "best seller": "Our cold coffee and cheese sandwich.",
    "drink": "Try our cold coffee.",
    "to eat": "Try our cheese sandwich.",
    "veg": "Yes, we have many veg options.",
    "offer": "Please ask our staff about today's offers.",
    "book": "Yes, please call or ask our staff.",
    "pay": "You can pay by cash, UPI or card.",
    "wifi": "Yes, ask our staff for the password.",
    "thank": "You are welcome. Enjoy your time!",
    "how are you": "I am doing great. Ready to help you!",
    "who are you": "I am Vector, a smart cafe chatbot made with Python.",
    "what can you do": "I can answer questions about our cafe.",
    "bye": "Goodbye!",
    "parking": "Yes, parking is available.",
}

def getResponseofBot(userQuestion):
    userQuestion = userQuestion.lower().replace("-", "")
    found = []

    for eachkey in responses:
        if eachkey in userQuestion:
            found.append(responses[eachkey])

    if found:
        return "\n".join(found)

    return "I don't know this yet. Try asking about: menu, timing, offer, wifi, pay or book."
