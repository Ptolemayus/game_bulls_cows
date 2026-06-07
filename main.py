import random

DIGITS_COUNT = 4
SEPARATOR = "-" * 47


def generate_secret_number():
    """Generuje tajné 4-miestne číslo bez opakujúcich sa číslic."""
    digits = list("0123456789")

    first_digit = random.choice(digits[1:])
    digits.remove(first_digit)

    secret = first_digit

    while len(secret) < DIGITS_COUNT:
        digit = random.choice(digits)
        secret += digit
        digits.remove(digit)

    return secret


def validate_guess(guess):
    """Kontroluje správnosť používateľského vstupu."""
    if not guess.isdigit():
        return "Input must contain only digits."

    if len(guess) != DIGITS_COUNT:
        return f"Number must contain {DIGITS_COUNT} digits."

    if guess[0] == "0":
        return "Number cannot start with 0."

    if len(set(guess)) != len(guess):
        return "Digits must not repeat."

    return None


def evaluate_guess(secret, guess):
    """Spočíta bulls a cows -> nápoveda."""
    bulls = 0
    cows = 0

    for index, digit in enumerate(guess):
        if digit == secret[index]:
            bulls += 1
        elif digit in secret:
            cows += 1

    return bulls, cows


def format_result(bulls, cows):
    """Pripraví výsledok v správnom tvare."""
    bull_word = "bull" if bulls == 1 else "bulls"
    cow_word = "cow" if cows == 1 else "cows"

    return f"{bulls} {bull_word}, {cows} {cow_word}"


def main():
    """Hlavná funkcia programu."""
    secret = generate_secret_number()
    attempts = 0

    print("Hi there!")
    print(SEPARATOR)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print(SEPARATOR)
    print("Enter a number:")
    print(SEPARATOR)

    while True:
        guess = input(">>> ").strip()

        error = validate_guess(guess)

        if error:
            print(error)
            print(SEPARATOR)
            continue

        attempts += 1

        bulls, cows = evaluate_guess(secret, guess)

        if bulls == DIGITS_COUNT:
            print("Correct, you've guessed the right number")
            print(f"in {attempts} guesses!")
            print(SEPARATOR)
            print("That's amazing!")
            break

        print(format_result(bulls, cows))
        print(SEPARATOR)


if __name__ == "__main__":
    main()