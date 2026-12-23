
import random


def random_no(level):
    a = random.randint(1, level)
    return a


def guessed_no():
    while True:
        try:
            b = int(input("Guess: "))
            if b > 0:
                return b
        except ValueError:
            continue


def main():
    while True:
        try:
            level = int(input("Level: "))
            if level > 0:
                break
        except ValueError:
            continue

    a = random_no(level)

    while True:
        b = guessed_no()

        if a == b:
            print("Just right!")
            break

        elif a > b:
            print("Too small!")

        else:
            print("Too large!")


main()
