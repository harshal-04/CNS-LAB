import numpy as np

# Function to convert letters to numbers
def text_to_numbers(text):
    return [ord(c.upper()) - ord('A') for c in text]

# Function to convert numbers to letters
def numbers_to_text(nums):
    return ''.join([chr(n % 26 + ord('A')) for n in nums])

# Function to create key matrix from key string
def create_key_matrix(key):
    key = key.upper().replace(" ", "")
    if len(key) != 4:  # For 2x2 matrix
        raise ValueError("Key must be exactly 4 characters for 2x2 Hill Cipher")

    nums = text_to_numbers(key)
    return np.array(nums).reshape(2, 2)

# Function to encrypt using Hill Cipher
def encrypt(plaintext, key_matrix):
    plaintext = plaintext.replace(" ", "").upper()

    # Make sure length is even for 2x2 matrix
    if len(plaintext) % 2 != 0:
        plaintext += 'X'  # padding

    ciphertext = ""
    for i in range(0, len(plaintext), 2):
        block = text_to_numbers(plaintext[i:i+2])
        block_vec = np.array(block).reshape(2, 1)

        # Matrix multiplication mod 26
        encrypted_vec = np.dot(key_matrix, block_vec) % 26
        ciphertext += numbers_to_text(encrypted_vec.flatten())
    return ciphertext

# Example usage
key = input("Enter 4-letter key: ")
key_matrix = create_key_matrix(key)

plaintext = input("Enter plaintext: ")
ciphertext = encrypt(plaintext, key_matrix)
print("Ciphertext:", ciphertext)
