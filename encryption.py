import random
import string

chars = string.punctuation + string.digits + string.ascii_letters + " "
chars = list(chars)
key = chars.copy()

random.shuffle(key)

#ENCRYPTION
def encryption():
    plain_text = input("Enter the text to encrypt: ")
    encrypted_text = ""

    for letter in plain_text:
        index = chars.index(letter)
        encrypted_text += key[index]

    print("Encrypted text:", encrypted_text)

#DECRYPTION
def decryption():
    encrypted_text = input("Enter the text to decrypt: ")
    decrypted_text = ""

    for letter in encrypted_text :
        index = key.index(letter)
        decrypted_text += chars[index]

    print("Decrypted text:", decrypted_text)


while True:

    print("------------------------------------")
    print("Welcome to the Encryption Program!")
    print("------------------------------------")
    enter = input("Please select an option:\n1. Encrypt\n2. Decrypt\n3. Exit\n")
    if enter == "1":
        encryption()
    elif enter == "2":
        decryption()
    elif enter == "3":
        break

print("Thank you for using our encryption program. Goodbye!")
       





