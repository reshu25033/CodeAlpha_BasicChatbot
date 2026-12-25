"""Task 4: Advanced rule-based chatbot."""
import operator
import random
import re
from datetime import datetime

HISTORY_FILE = "chat_history.txt"
OPERATORS = {"+": operator.add, "-": operator.sub,
             "*": operator.mul, "/": operator.truediv}

RULES = {
    r"\bhow are you\b": ["I'm fine, thanks!", "Doing great! And you?"],
    r"\b(hello|hi|hey)\b": ["Hi!", "Hello there!", "Hey!"],
    r"\byour name\b": ["I'm PyBot, a Python chatbot."],
    r"\bjoke\b": ["Why do programmers prefer dark mode? Light attracts bugs.",
                  "I told my computer I needed a break. It froze."],
    r"\bthank(s| you)\b": ["You're welcome!", "Happy to help!"],
}


def calculate(message):
    match = re.search(r"(-?\d+(?:\.\d+)?)\s*([-+*/])\s*(-?\d+(?:\.\d+)?)", message)
    if not match:
        return None
    first, symbol, second = match.groups()
    if symbol == "/" and float(second) == 0:
        return "I can't divide by zero."
    result = OPERATORS[symbol](float(first), float(second))
    return f"The answer is {result:g}"


def get_reply(message, memory):
    text = message.lower().strip()

    name = re.search(r"\bmy name is (\w+)", text)
    if name:
        memory["name"] = name.group(1).title()
        return f"Nice to meet you, {memory['name']}!"
    if "my name" in text:
        if "name" in memory:
            return f"Your name is {memory['name']}."
        return "You haven't told me your name yet."

    answer = calculate(text)
    if answer:
        return answer
    if re.search(r"\btime\b", text):
        return datetime.now().strftime("It's %I:%M %p.")
    if re.search(r"\bdate\b", text):
        return datetime.now().strftime("Today is %d %B %Y.")
    if re.search(r"\bhelp\b", text):
        return ("Try: hello, my name is ..., what is my name, "
                "12 * 5, time, date, joke, bye")

    for pattern, replies in RULES.items():
        if re.search(pattern, text):
            return random.choice(replies)
    return "Sorry, I don't understand. Type 'help'."


def save_chat(user, bot):
    with open(HISTORY_FILE, "a", encoding="utf-8") as file:
        file.write(f"You: {user}\nPyBot: {bot}\n")


def main():
    memory = {}
    print("PyBot: Hello! Type 'help' for options or 'bye' to exit.")

    while True:
        user = input("You: ")
        if user.lower().strip(" !.") in ("bye", "exit", "quit"):
            reply = "Goodbye!"
        else:
            reply = get_reply(user, memory)
        print("PyBot:", reply)
        save_chat(user, reply)
        if reply == "Goodbye!":
            break


if __name__ == "__main__":
    main()
