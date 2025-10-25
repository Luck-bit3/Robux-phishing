import random

# Liste de mots courants
common_words = [
    "password", "123456", "qwerty", "letmein", "welcome", "admin", "user", "test",
    "password1", "qwerty123", "123456789", "football", "baseball", "welcome1", "login",
    "password123", "qwertyuiop", "123123", "abc123", "password2", "1234567", "12345678",
    "12345", "123456a", "123456b", "123456c", "123456d", "123456e", "123456f", "123456g",
    "123456h", "123456i", "123456j", "123456k", "123456l", "123456m", "123456n", "123456o",
    "123456p", "123456q", "123456r", "123456s", "123456t", "123456u", "123456v", "123456w",
    "123456x", "123456y", "123456z"
]

# Caractères spéciaux
special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?/`~"

def generate_realistic_password():
    # Sélectionner un mot de passe de la liste de mots courants
    base_password = random.choice(common_words)
    # Ajouter des chiffres et des caractères spéciaux
    password = base_password + str(random.randint(10, 99)) + random.choice(special_chars)
    return password

# Nombre de mots de passe à générer
num_passwords = 1000

# Ouvrir un fichier pour écrire les mots de passe
with open('passwords.txt', 'w') as file:
    for _ in range(num_passwords):
        password = generate_realistic_password()
        file.write(password + '\n')

print(f"{num_passwords} mots de passe réalistes ont été générés et enregistrés dans 'passwords.txt'.")
