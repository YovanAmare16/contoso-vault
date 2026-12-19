ALPHABET_SIZE: int = 26

def shift_char(character: str, key: int) -> str:

    if not character.isalpha():
        return character
    
    elif character.isupper():
        first_letter: str = "A"

    else:
        first_letter: str = "a"

    # position of the character in the alphabet
    position: int = ord(character) - ord(first_letter)

    # shift the position based on the key and wrap it around with modulus
    shifted_position: int = (position + key) % ALPHABET_SIZE
            
    shifted_character: str = chr(ord(first_letter) + shifted_position)
            
    return shifted_character


def encrypt(message: str, key: int) -> str:

    ciphertext: str = ""

    for i in message:
        ciphertext += shift_char(i, key)

    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:

    return encrypt(ciphertext, -key)


message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)
print(f"Ciphertext: {ciphertext}")

plaintext: str = decrypt(ciphertext, key)
print(f"Plaintext: {plaintext}")

assert message == plaintext