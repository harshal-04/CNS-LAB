import math

# Function to create column order from keyword
def get_order_from_keyword(keyword):
    keyword = keyword.upper()
    # Enumerate positions, then sort alphabetically by letter
    sorted_key = sorted(list(enumerate(keyword)), key=lambda x: x[1])
    order = [pos for pos, _ in sorted_key]
    return order

# Encryption
def encrypt_message(message, keyword):
    message = message.replace(" ", "").upper()
    col = len(keyword)
    row = math.ceil(len(message) / col)

    # Create the matrix row-wise
    matrix = [['' for _ in range(col)] for _ in range(row)]
    idx = 0
    for r in range(row):
        for c in range(col):
            if idx < len(message):
                matrix[r][c] = message[idx]
                idx += 1
            else:
                matrix[r][c] = 'X'  # padding

    # Get column order from keyword
    order = get_order_from_keyword(keyword)

    # Read columns in order
    cipher = ''
    for c in order:
        for r in range(row):
            cipher += matrix[r][c]
    return cipher

# Decryption
def decrypt_message(cipher, keyword):
    cipher = cipher.replace(" ", "").upper()
    col = len(keyword)
    row = math.ceil(len(cipher) / col)
    matrix = [['' for _ in range(col)] for _ in range(row)]

    # Get column order from keyword
    order = get_order_from_keyword(keyword)

    # Fill matrix column-wise
    idx = 0
    for c in order:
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
keyword = input("Enter the keyword: ")

cipher = encrypt_message(message, keyword)
print("Ciphertext:", cipher)

plain = decrypt_message(cipher, keyword)
print("Decrypted text:", plain)
 