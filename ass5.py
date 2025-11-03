def rail_fence_encrypt(text, key):
    text = text.replace(" ", "").upper()
    rail = ['' for _ in range(key)]
    row, step = 0, 1

    for char in text:
        rail[row] += char
        if row == 0:
            step = 1
        elif row == key - 1:
            step = -1
        row += step

    return ''.join(rail)


def rail_fence_decrypt(cipher, key):
    cipher = cipher.replace(" ", "").upper()
    rail_matrix = [['\n' for _ in range(len(cipher))] for _ in range(key)]
    row, step = 0, 1

    # Mark zig-zag pattern
    for i in range(len(cipher)):
        rail_matrix[row][i] = '*'
        if row == 0:
            step = 1
        elif row == key - 1:
            step = -1
        row += step

    # Fill cipher letters
    index = 0
    for r in range(key):
        for c in range(len(cipher)):
            if rail_matrix[r][c] == '*' and index < len(cipher):
                rail_matrix[r][c] = cipher[index]
                index += 1

    # Read matrix in zig-zag
    result = []
    row, step = 0, 1
    for i in range(len(cipher)):
        result.append(rail_matrix[row][i])
        if row == 0:
            step = 1
        elif row == key - 1:
            step = -1
        row += step

    return ''.join(result)


# --- Main Program ---
plaintext = input("Enter the plaintext: ")
key = int(input("Enter the number of rails: "))

ciphertext = rail_fence_encrypt(plaintext, key)
print("Ciphertext:", ciphertext)

decrypted = rail_fence_decrypt(ciphertext, key)
print("Decrypted text:", decrypted)
