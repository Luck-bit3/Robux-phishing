import hashlib
import string

def is_valid_md5(hash_string):
    return len(hash_string) == 32 and all(c in string.hexdigits for c in hash_string)

def check_md5_file(file_path):
    with open(file_path, 'r') as file:
        for line in file:
            hash_string = line.strip()
            if not is_valid_md5(hash_string):
                print(f"Invalid MD5 hash: {hash_string}")
            else:
                print(f"Valid MD5 hash: {hash_string}")

file_path = 'google_play_codes_hashes.txt'
check_md5_file(file_path)
