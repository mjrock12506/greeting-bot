import random

def greet(name):
    greetings = [
        f"Hello, {name}!",
        f"Hey there, {name}!",
        f"Good to see you, {name}!",
        f"Welcome back, {name}!",
        f"Howdy, {name}!",
    ]
    return random.choice(greetings)

if __name__ == "__main__":
    name = input("What is your name? ")
    print(greet(name))