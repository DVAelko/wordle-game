import choosing_word, getting_definition, checking_word

def main():
    word = choosing_word.choosing_word()
    getting_definition.get_definition(word)

    word_symbols = list(word)
    for i in range(len(word_symbols)):
        if word_symbols[i] == '-':
            word_symbols[i] = '—'
        else:
            word_symbols[i] = '_'
    print(word_symbols)

    number_of_tries = 0

    number_of_tries = checking_word.checking_word(number_of_tries, word)

    while number_of_tries < 3:
        number_of_tries = checking_word.checking_word(number_of_tries, word)
        if number_of_tries == -1:
            break
    if number_of_tries == 3:
        print(f"The word was {word}")

while True:
    main()
    again = input("Play again? y/n: ")
    if again != "y":
        break

