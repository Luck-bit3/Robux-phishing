import random
import string
import hashlib
from termcolor import colored

def generate_code():
    return '-'.join([''.join(random.choices(string.ascii_uppercase + string.digits, k=4)) for _ in range(4)])

def generate_md5_hash(code):
    return hashlib.md5(code.encode()).hexdigest()

def generate_codes_and_hashes(num_codes):
    codes = []
    hashes = []
    for _ in range(num_codes):
        code = generate_code()
        codes.append(code)
        hash_value = generate_md5_hash(code)
        hashes.append(hash_value)
        print(colored(f"Generated Code: {code} -> MD5 Hash: {hash_value}", 'green'))  # Affichage coloré
    return codes, hashes

def write_to_file(file_path, data):
    with open(file_path, "w") as outfile:
        for item in data:
            outfile.write(item + "\n")

def main():
    num_codes = 10  # Réduisez ce nombre pour des tests rapides
    codes, hashes = generate_codes_and_hashes(num_codes)

    write_to_file("google_play_codes.txt", codes)
    write_to_file("google_play_codes_hashes.txt", hashes)

    print("\nVerification of MD5 Hashes:")
    for hash_value in hashes:
        if is_valid_md5(hash_value):
            print(colored(f"Valid MD5 hash: {hash_value}", 'green'))
        else:
            print(colored(f"Invalid MD5 hash: {hash_value}", 'red'))

def is_valid_md5(hash_string):
    return len(hash_string) == 32 and all(c in string.hexdigits for c in hash_string)

if __name__ == "__main__":
    main()
