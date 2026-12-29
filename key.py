from cryptography.fernet import Fernet
import os


def load_key():
    if os.path.exists("secret.key"):
        with open("secret.key", "rb") as key_file:
            key = key_file.read()
    else:
        key = Fernet.generate_key()
        with open("secret.key", "wb") as key_file:
            key_file.write(key)
    return key


key = load_key()
fernet = Fernet(key)


def encrypt_file(file_path):
    with open(file_path, "rb") as f:
        data = f.read()
    encrypted = fernet.encrypt(data)
    with open(file_path, "wb") as f:
        f.write(encrypted)
    print(f"{file_path} encrypted!")


def decrypt_file(file_path):
    with open(file_path, "rb") as f:
        data = f.read()
    decrypted = fernet.decrypt(data)
    with open(file_path, "wb") as f:
        f.write(decrypted)
    print(f"{file_path} decrypted!")


file_to_protect = "file name*"

action = input("(e/d)").lower()
if action == "e":
    encrypt_file(file_to_protect)
elif action == "d":
    decrypt_file(file_to_protect)
else:
    print("Error!")
