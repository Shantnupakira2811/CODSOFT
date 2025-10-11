import random
import string

def generate_password():
    print("--- Welcome to the Password Generator!---")
    
    length = int(input("Enter the length of Password: "))
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation
    all_characters = lowercase + uppercase + digits + symbols

    password = ''.join(random.choice(all_characters) for _ in range(length))
    print(f"\n Generated password is: {password}")

generate_password()
