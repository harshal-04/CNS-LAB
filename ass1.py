def caesar_cipher(text, shift, mode):
    result = ""
    if mode == "decrypt":
        shift = -shift
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char  
    return result


mode = input("Do you want to encrypt or decrypt? (enter 'encrypt' or 'decrypt'): ").lower()
if mode not in ['encrypt', 'decrypt']:
    print("Invalid mode selected. Please enter 'encrypt' or 'decrypt'.")
else:
    message = input("Enter the message : ")
    shift = int(input("Enter the shift key : "))
    result = caesar_cipher(message, shift, mode)
    print(f"{mode.capitalize()}ed Message:", result)