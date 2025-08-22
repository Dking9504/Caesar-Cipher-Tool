"""
Caesar Cipher Tool
------------------
A simple Python program to encrypt and decrypt text using the Caesar Cipher algorithm.

Features:
- Encrypt text by shifting letters by a user-defined number.
- Decrypt text by reversing the shift.
- Supports uppercase and lowercase alphabets; non-letter characters remain unchanged.

Usage:
Run the script and follow the prompts:
- Enter your message.
- Enter the shift value (integer).
- Choose 'e' to encrypt or 'd' to decrypt.
"""

def encrypt_caesar(plaintext, shift):
    result = ""
    for char in plaintext:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            result += chr((ord(char) - offset + shift) % 26 + offset)
        else:
            result += char
    return result

def decrypt_caesar(ciphertext, shift):
    result = ""
    for char in ciphertext:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            result += chr((ord(char) - offset - shift) % 26 + offset)
        else:
            result += char
    return result

if __name__ == "__main__":
    message = input("Enter your message: ")
    shift = int(input("Enter shift value (integer): "))
    choice = input("Type 'e' to encrypt or 'd' to decrypt: ").lower()

    if choice == 'e':
        print("Encrypted message:", encrypt_caesar(message, shift))
    elif choice == 'd':
        print("Decrypted message:", decrypt_caesar(message, shift))
    else:
        print("Invalid choice. Please enter 'e' or 'd'.")
