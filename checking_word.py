def checking_word(number_of_tries, word):
    entered_word = input().lower()
    len_word = len(word)
    len_e_word = len(entered_word)
    counter_anyplace = 0

    if entered_word == word:
        print(f"You're correct! It was {word}")
        print(f"Wanna go again?")
        if input("y of n?") == "y":
            main()
        return -1

    else:
        word_letters = list(word)
        for i in range(len_e_word):
            if entered_word[i] in word_letters:
                counter_anyplace +=1
                word_letters.pop(word_letters.index(entered_word[i]))
        counter_exact = 0
        if len_word >= len_e_word:
            for g in range(len_e_word):
                if entered_word[g] == word[g]:
                    counter_exact += 1
        else:
            for h in range(len_word):
                if entered_word[h] == word[h]:
                    counter_exact += 1
        print(f"Not exactly. You've got {counter_anyplace} of letters and exactly {counter_exact} of them are in their places. You have {2 - number_of_tries} tries left.")
        number_of_tries += 1
        return number_of_tries