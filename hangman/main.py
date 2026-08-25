import sys
from random import choice
from hangman import stages


def main():

    hang_stages = stages
    words = get_words()
    mistakes_left = 6
    
    word = list(choice(words))
    word_len = len(word)
    current_guess = list("*" * word_len)
    used_chars = []

    while True:

        print_state_of_guess(used_chars, current_guess)

        char = get_next_letter(used_chars)
        used_chars.append(char)

        if char in word:
            current_guess = open_letters(word, current_guess, char)
        else:
            mistakes_left = mistake_case(mistakes_left, hang_stages, word)


def get_words():
    with open("words.txt") as file:
        for word in file:
            words_list = word.split(" ")
            return words_list

def print_state_of_guess(used_chars, current_guess):
    print(f"Использованные буквы: ", end="")
    print(*used_chars)
    print("".join(current_guess))


def get_next_letter(used_chars):
    char = ""
    while True:
        char = input("Next letter: ").strip().lower()
        if len(char) != 1:
            print("Input only 1 letter")
            continue
        elif not("а" <= char <= "я"):
            print("letter must be Russian")
            continue
        elif char in used_chars:
            print("Already used")
            continue
        break

    return char


def open_letters(word, current_guess, char):
    for i in range(len(word)):
        if word[i] == char:
            current_guess[i] = word[i]
    validate_win(current_guess, word)
    return current_guess


def mistake_case(mistakes_left, hang_stages, word):
    mistakes_left -= 1
    print(f"У вас осталось {mistakes_left} ошибок")
    print("This letter is not in a word")
    print(hang_stages[mistakes_left])
    validate_loss(mistakes_left, word)
    return mistakes_left


def validate_win(current_guess, word):
    if current_guess == word:
        print("You won")
        print("The word was: ", "".join(word))
        new_game()


def validate_loss(mistakes_left, word):
    if mistakes_left == 0:
        print("You lost")
        print("The word was: ", "".join(word))
        new_game()
    

def new_game():
    state = ""
    while state != "s":
        state = input("Do you want to start a new game or quit? (s or q): ").strip().lower()
        if state == "q":
            print("Thanks for playing")
            sys.exit()  

    main()


new_game()