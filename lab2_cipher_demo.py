# Laboratory work №2
# Classical ciphers demonstration: Caesar and Vigenere

ALPHABET = "abcdefghijklmnopqrstuvwxyz"

def caesar_encrypt(text, shift):
    result = ""
    for char in text.lower():
        if char in ALPHABET:
            index = ALPHABET.index(char)
            new_index = (index + shift) % len(ALPHABET)
            result += ALPHABET[new_index]
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    result = ""
    for char in text.lower():
        if char in ALPHABET:
            index = ALPHABET.index(char)
            new_index = (index - shift) % len(ALPHABET)
            result += ALPHABET[new_index]
        else:
            result += char
    return result

def vigenere_encrypt(text, key):
    result = ""
    key = key.lower()
    key_index = 0

    for char in text.lower():
        if char in ALPHABET:
            text_index = ALPHABET.index(char)
            key_char = key[key_index % len(key)]
            key_shift = ALPHABET.index(key_char)
            new_index = (text_index + key_shift) % len(ALPHABET)
            result += ALPHABET[new_index]
            key_index += 1
        else:
            result += char
    return result

def vigenere_decrypt(text, key):
    result = ""
    key = key.lower()
    key_index = 0

    for char in text.lower():
        if char in ALPHABET:
            text_index = ALPHABET.index(char)
            key_char = key[key_index % len(key)]
            key_shift = ALPHABET.index(key_char)
            new_index = (text_index - key_shift) % len(ALPHABET)
            result += ALPHABET[new_index]
            key_index += 1
        else:
            result += char
    return result

if __name__ == "__main__":
    print("=== Cipher Demo ===")
    text = input("Введіть текст: ")
    name = input("Введіть ім'я (для ключа Віженера, латиницею): ")
    dob = input("Введіть рік народження (числом): ")

    shift = sum(int(d) for d in dob if d.isdigit())

    print("\n--- Caesar ---")
    caesar_enc = caesar_encrypt(text, shift)
    print("Зашифровано:", caesar_enc)
    print("Розшифровано:", caesar_decrypt(caesar_enc, shift))

    print("\n--- Vigenere ---")
    vig_enc = vigenere_encrypt(text, name)
    print("Зашифровано:", vig_enc)
    print("Розшифровано:", vigenere_decrypt(vig_enc, name))
