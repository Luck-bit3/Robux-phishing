import subprocess

def crack_password(hash_file, wordlist):
    command = f"john --wordlist={wordlist} {hash_file}"
    process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    stdout, stderr = process.communicate()
    print("Output:", stdout.decode())
    print("Errors:", stderr.decode())
    if "cracked" in stdout.decode():
        print("Password cracked!")
    else:
        print("Password not cracked.")

hash_file = "hashed_passwords.txt"
wordlist = "rockyou.txt"

crack_password(hash_file, wordlist)

