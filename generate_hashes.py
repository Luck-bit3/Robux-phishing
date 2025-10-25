import hashlib

def generate_md5_hash(code):
    return hashlib.md5(code.encode()).hexdigest()

def generate_codes_and_hashes(num_codes):
    codes = []
    hashes = []
    for i in range(num_codes):
        code = generate_code()
        codes.append(code)
        hashes.append(generate_md5_hash(code))
    return codes, hashes

def generate_code():
    import random
    import string
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=4)) + '-' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=4)) + '-' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=4)) + '-' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))

num_codes = 1000000
codes, hashes = generate_codes_and_hashes(num_codes)

# Écrire les hachages dans un fichier
with open("google_play_codes_hashes.txt", "w") as outfile:
    for hash in hashes:
        outfile.write(hash + "\n")
