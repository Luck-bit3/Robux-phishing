import hashlib

def generate_md5_hash(code):
    return hashlib.md5(code.encode()).hexdigest()

def hash_codes(file_path):
    with open(file_path, 'r') as file:
        hashes = []
        for line in file:
            code = line.strip()
            hash_value = generate_md5_hash(code)
            hashes.append(hash_value)
    return hashes

file_path = 'google_play_codes.txt'
hashes = hash_codes(file_path)

# Écrire les hachages dans un fichier
with open("google_play_codes_hashes.txt", "w") as outfile:
    for hash_value in hashes:
        outfile.write(hash_value + "\n")
