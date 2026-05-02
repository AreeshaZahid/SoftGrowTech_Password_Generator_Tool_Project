import random
import string

def generate_password(length):
    # Define character sets
    letters = string.ascii_letters
    digits = string.digits
    special_chars = string.punctuation

    # Combine all characters
    all_characters = letters + digits + special_chars

    # Generate password
    password = ''.join(random.choice(all_characters) for _ in range(length))
    
    return password


def main():
    print("=== Secure Password Generator ===")
    
    try:
        length = int(input("Enter desired password length: "))
        
        if length <= 0:
            print("Password length must be greater than 0.")
            return
        
        password = generate_password(length)
        
        print("\nGenerated Password:")
        print(password)
    
    except ValueError:
        print("Please enter a valid number.")


if __name__ == "__main__":
    main()