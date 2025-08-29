import random
import string

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    characters = ""

    if use_upper:
        characters += string.ascii_uppercase
    if use_lower:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        return "Error: No character types selected!"

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def get_boolean_input(prompt):
    choice = input(prompt + " (y/n): ").strip().lower()
    return choice == 'y'

def main():
    print("=== Password Generator ===")
    
    try:
        length = int(input("Enter desired password length: "))
        if length <= 0:
            print("Password length must be greater than 0.")
            return
    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    use_upper = get_boolean_input("Include uppercase letters?")
    use_lower = get_boolean_input("Include lowercase letters?")
    use_digits = get_boolean_input("Include digits?")
    use_symbols = get_boolean_input("Include symbols (e.g. @, #, $)?")

    password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)

    print("\nGenerated Password:")
    print(password)

if __name__ == "__main__":
    main()
