import random
import string

def generate_password(length, use_letters=True, use_numbers=True, use_symbols=True):
    characters = ''
    if use_letters:
        characters += string.ascii_letters
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
    if not characters:
        return None
    return ''.join(random.choice(characters) for _ in range(length))

def main():
    try:
        length = int(input("Enter password length: "))
        if length <= 0:
            print("Length should be a positive integer.")
            return
        print("Include letters? (y/n): ", end="")
        use_letters = input().lower() == 'y'
        print("Include numbers? (y/n): ", end="")
        use_numbers = input().lower() == 'y'
        print("Include symbols? (y/n): ", end="")
        use_symbols = input().lower() == 'y'
        
        password = generate_password(length, use_letters, use_numbers, use_symbols)
        if password:
            print(f"Generated Password: {password}")
        else:
            print("No character types selected.")
    except ValueError:
        print("Invalid input. Length must be an integer.")

if __name__ == "__main__":
    main()
