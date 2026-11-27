"""Hangman - a text-based word guessing game (CodeAlpha Python Internship, Task 1)."""
import random

WORDS = ["python", "internship", "developer", "variable", "function"]
MAX_WRONG = 6

STAGES = [
    "  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
]


def show_state(word, guessed, wrong):
    print("\n" + STAGES[len(wrong)])
    print("\nWord:  " + " ".join(c if c in guessed else "_" for c in word))
    print(f"Wrong guesses ({len(wrong)}/{MAX_WRONG}): {' '.join(sorted(wrong)) or '-'}")


def ask_letter(used):
    while True:
        guess = input("\nGuess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please type exactly one letter (a-z).")
        elif guess in used:
            print(f"You already tried '{guess}'. Pick another one.")
        else:
            return guess


def play_round():
    word = random.choice(WORDS)
    guessed, wrong = set(), set()
    while len(wrong) < MAX_WRONG and not set(word) <= guessed:
        show_state(word, guessed, wrong)
        guess = ask_letter(guessed | wrong)
        if guess in word:
            guessed.add(guess)
            print(f"Nice! '{guess}' is in the word.")
        else:
            wrong.add(guess)
            print(f"Sorry, no '{guess}'.")
    show_state(word, guessed, wrong)
    if set(word) <= guessed:
        print(f"\n🎉 You won! The word was '{word}'.")
    else:
        print(f"\n💀 Game over. The word was '{word}'.")


def main():
    print("=== HANGMAN ===\nGuess the word one letter at a time. You get 6 mistakes.")
    while True:
        play_round()
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
