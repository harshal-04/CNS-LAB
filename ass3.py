def prepare_text(text):
    text = text.upper().replace("J", "I").replace(" ", "")
    prepared = ""
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i + 1] if i + 1 < len(text) else 'X'
        if a == b:
            prepared += a + 'X'
            i += 1
        else:
            prepared += a + b
            i += 2
    if len(prepared) % 2 != 0:
        prepared += 'X'
    return prepared


def generate_key_square(key):
    key = key.upper().replace("J", "I")
    key_square = ""
    for char in key:
        if char not in key_square and char.isalpha():
            key_square += char
    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":  # J is merged with I
        if char not in key_square:
            key_square += char
    square = [list(key_square[i:i+5]) for i in range(0, 25, 5)]
    return square


def find_position(square, letter):
    for i in range(5):
        for j in range(5):
            if square[i][j] == letter:
                return i, j
    return None


def encrypt_digraph(a, b, square):
    row1, col1 = find_position(square, a)
    row2, col2 = find_position(square, b)
    if row1 == row2:
        return square[row1][(col1 + 1) % 5] + square[row2][(col2 + 1) % 5]
    elif col1 == col2:
        return square[(row1 + 1) % 5][col1] + square[(row2 + 1) % 5][col2]
    else:
        return square[row1][col2] + square[row2][col1]


def decrypt_digraph(a, b, square):
    row1, col1 = find_position(square, a)
    row2, col2 = find_position(square, b)
    if row1 == row2:
        return square[row1][(col1 - 1) % 5] + square[row2][(col2 - 1) % 5]
    elif col1 == col2:
        return square[(row1 - 1) % 5][col1] + square[(row2 - 1) % 5][col2]
    else:
        return square[row1][col2] + square[row2][col1]


def playfair_cipher(text, key, mode):
    square = generate_key_square(key)
    text = prepare_text(text)
    result = ""
    for i in range(0, len(text), 2):
        a, b = text[i], text[i + 1]
        if mode == 'encrypt':
            result += encrypt_digraph(a, b, square)
        else:
            result += decrypt_digraph(a, b, square)
    return result


# --- Main Program with Key = "LDRP" ---
mode = input("Enter 'encrypt' or 'decrypt': ").lower()
message = input("Enter the message: ")
keyword = "LDRP"

if mode in ['encrypt', 'decrypt']:
    result = playfair_cipher(message, keyword, mode)
    print(f"{mode.capitalize()}ed Message:", result)
else:
    print("Invalid mode.")
