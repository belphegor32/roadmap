import sys
from random import choice
from hangman import stages

def main():

    hang_stages = stages
    words = [ "автомобиль", "апельсин", "библиотека", "вертолет", "государство", "движение", "животное", "заявление", "институт", "календарь", "литература", "материал", "направление", "общество", "пассажир", "результат", "самолет", "телевизор", "университет", "фантазия", "характер", "человек", "шоколад", "электричество", "юрист", "ящерица" ]
    mistakes_left = 6
    

    word = list(choice(words))
    word_len = len(word)
    current_guess = list("*" * word_len)
    used_chars = []
    idx = 0

    while True:

        print(f"Использованные буквы: ", end="")
        print(*used_chars)
        print("".join(current_guess))

        char = input("Next letter: ").strip().lower()
        if len(char) != 1:
            print("Input only 1 char")
            continue
        if char in used_chars:
            print("Already used")
            continue

        if char in word:
            for i in range(len(word)):
                if word[i] == char:
                    current_guess[i] = word[i]

            if current_guess == word:
                print("You won")
                print("The word was: ", "".join(word))
                new_game()
        else:
            mistakes_left -= 1
            print(f"У вас осталось {mistakes_left} ошибок")
            print("This letter is not in a word")
            print(hang_stages[mistakes_left])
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