# generate_random_passwords.py

import random
import string

def generate_random_password(length=8):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

# Exemple d'utilisation
if __name__ == "__main__":
    print(generate_random_password())
