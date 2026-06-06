import random
import string

def get_characters(use_letters, use_digits, use_symbols):
    chars = ""
    if use_letters:
        chars += string.ascii_letters
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation
    return chars


def check_strength(password):
    length = len(password)
    has_letter = any(c.isalpha() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    if length >= 12 and has_letter and has_digit and has_symbol:
        return "STRONG 💪"
    elif length >= 8:
        return "MEDIUM ⚡"
    else:
        return "WEAK ⚠️"


def generate_password(length, chars):
    return ''.join(random.choice(chars) for _ in range(length))


print("===== ADVANCED PASSWORD GENERATOR =====")

try:
    length = int(input("Enter password length: "))

    print("\nSelect options (yes/no):")
    letters = input("Include letters? ").lower() == "yes"
    digits = input("Include numbers? ").lower() == "yes"
    symbols = input("Include symbols? ").lower() == "yes"

    characters = get_characters(letters, digits, symbols)

    if not characters:
        print("You must select at least one option!")
    else:
        count = int(input("\nHow many passwords to generate? "))

        print("\nGenerated Passwords:\n")

        for i in range(count):
            password = generate_password(length, characters)
            strength = check_strength(password)

            print(f"{i+1}. {password}  →  {strength}")

except ValueError:
    print("Please enter valid numbers only!")