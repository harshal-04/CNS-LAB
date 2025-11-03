import math

# Encryption
def encrypt_message(message, key_nums):
    message = message.replace(" ", "").upper()
    col = len(key_nums)
    row = math.ceil(len(message) / col)

    # Fill the matrix row-wise
    matrix = [['' for _ in range(col)] for _ in range(row)]
    idx = 0
    for r in range(row):
        for c in range(col):
            if idx < len(message):
                matrix[r][c] = message[idx]
                idx += 1
            else:
                matrix[r][c] = 'X'  # padding

    # Read columns in user-specified order
    cipher = ''
    for num in key_nums:
        c = num - 1  # convert to 0-based index
        for r in range(row):
            cipher += matrix[r][c]
    return cipher

# Decryption
def decrypt_message(cipher, key_nums):
    cipher = cipher.replace(" ", "").upper()
    col = len(key_nums)
    row = math.ceil(len(cipher) / col)

    # Fill matrix column-wise
    matrix = [['' for _ in range(col)] for _ in range(row)]
    idx = 0
    for num in key_nums:
        c = num - 1
        for r in range(row):
            if idx < len(cipher):
                matrix[r][c] = cipher[idx]
                idx += 1

    # Read row-wise
    plaintext = ''
    for r in range(row):
        for c in range(col):
            plaintext += matrix[r][c]
    return plaintext

# --- Main Program ---
message = input("Enter the message: ")
key_input = input("Enter column numbers separated by spaces (e.g., 3 1 4 2): ")
key_nums = list(map(int, key_input.split()))

cipher = encrypt_message(message, key_nums)
print("Ciphertext:", cipher)

plain = decrypt_message(cipher, key_nums)
print("Decrypted text:", plain)
