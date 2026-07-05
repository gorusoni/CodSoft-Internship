import random
import string

def generate_password(length, use_digits=True, use_special=True):
    # Always include lowercase and uppercase alphabets
    chars = string.ascii_letters
    
    if use_digits:
        chars += string.digits
    if use_special:
        chars += string.punctuation

    # Ensure there is a character pool to choose from
    if not chars:
        return "Error: No character types selected."

    # Generate random characters matching the specified length
    password = "".join(random.choice(chars) for _ in range(length))
    return password

def main():
    print("--- Password Generator ---")
    
    while True:
        try:
            length = int(input("\nEnter the desired length of the password: "))
            if length < 4:
                print("For better security, please choose a length of 4 or more.")
                continue
            break
        except ValueError:
            print("Please enter a valid whole number for the length.")

    # Optional complexity prompts
    include_numbers = input("Include numbers? (y/n, default: y): ").strip().lower() != 'n'
    include_special = input("Include special characters? (y/n, default: y): ").strip().lower() != 'n'

    password = generate_password(length, include_numbers, include_special)
    
    print("\n-----------------------------")
    print(f"Generated Password: {password}")
    print("-----------------------------")

if __name__ == "__main__":
    main()
