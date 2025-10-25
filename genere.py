# generate_passwords.py

import itertools

# Liste de caractères possibles
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"

# Longueur maximale du mot de passe
max_length = 8

# Générer toutes les combinaisons possibles de mots de passe
with open('generated_passwords.txt', 'w') as file:
    for length in range(1, max_length + 1):
        for password in itertools.product(characters, repeat=length):
            file.write(''.join(password) + '\n')

