import random
import string

def generate_code():
    return '-'.join([''.join(random.choices(string.ascii_uppercase + string.digits, k=4)) for _ in range(4)])

def generate_codes(num_codes):
    codes = []
    for _ in range(num_codes):
        code = generate_code()
        codes.append(code)
    return codes

num_codes = 1000000
codes = generate_codes(num_codes)

# Écrire les codes dans un fichier
with open("google_play_codes.txt", "w") as outfile:
    for code in codes:
        outfile.write(code + "\n")
