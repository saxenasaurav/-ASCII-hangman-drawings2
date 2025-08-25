import random

WORDS = ["UMBRELLA", "COMPUTER", "TELESCOPE", "SMARTPHONE", "PYTHON"]

def play_hangman():
    secret = random.choice(WORDS)
    secret_lower = secret.lower()

    guessed_state = ["_"] * len(secret)
    tried_letters = []
    attempts_left = 6

    print("Welcome to Hangman!")
    print("Guess the word (one letter at a time).")
    print("Word:", " ".join(guessed_state))
    print(f"You have {attempts_left} incorrect guesses left.\n")

    while attempts_left > 0 and "_" in guessed_state:
        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a SINGLE alphabetic letter only.\n")
            continue

        if guess in tried_letters:
            print("You already tried that letter. Pick another.\n")
            continue

        tried_letters.append(guess)

        if guess in secret_lower:
            for i, ch in enumerate(secret_lower):
                if ch == guess:
                    guessed_state[i] = secret[i]
            print("Good guess!")
        else:
            attempts_left -= 1
            print("Wrong guess!")

        print("Word:", " ".join(guessed_state))
        print("Tried:", ", ".join(tried_letters))
        print(f"Attempts left: {attempts_left}\n")

    if "_" not in guessed_state:
        print(f"🎉 You WIN! The word was: {secret}")
    else:
        print(f"😞 You LOST. The word was: {secret}")

if __name__ == "__main__":
    play_hangman()
