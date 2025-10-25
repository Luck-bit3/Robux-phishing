# Define a list of possible characters that can be used in the password
possible_characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

# Define the actual password (replace it with the actual password you want to guess)
actual_password = "password123"

# Initialize an empty string to store the guessed password
guessed_password = ""

# Loop until the guessed password matches the actual password
while guessed_password != actual_password:
    # Generate a random password of a certain length using the possible characters
    guessed_password = "".join(random.choice(possible_characters) for _ in range(len(actual_password)))

    # Check if the generated password matches the actual password
    if guessed_password == actual_password:
        return guessed_password

guessedpassword = robloxpasswordguesser()
print(f”The guessed password is: {guessedpassword}”)
