def encrypt(message, keyword):
    result = ""
    keyword = keyword.lower()
    j = 0  # Index for keyword

    for char in message:
        if char.isalpha():
            shift = ord(keyword[j % len(keyword)]) - ord('a')
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
            j += 1
        else:
            result += char
    return result


def decrypt(ciphertext, keyword):
    result = ""
    keyword = keyword.lower()
    j = 0

    for char in ciphertext:
        if char.isalpha():
            shift = ord(keyword[j % len(keyword)]) - ord('a')
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base - shift) % 26 + base)
            j += 1
        else:
            result += char
    return result


# --- Main Program ---
mode = input("Enter 'encrypt' or 'decrypt': ").lower()
message = input("Enter the message: ")
keyword = input("Enter the keyword: ")

if mode == "encrypt":
    print("Encrypted Message:", encrypt(message, keyword))
elif mode == "decrypt":
    print("Decrypted Message:", decrypt(message, keyword))
else:
    print("Invalid mode.")
