import random
def choosing_word():
    with open("words.txt", "r", encoding="utf-8") as file:
        words = file.read().splitlines()

    word = random.choice(words)
    return word



