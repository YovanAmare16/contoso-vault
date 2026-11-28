message: str = input('Message: ')
key: int = int(input('Key: '))


cipher_text: str = ''
origin_text: str = ''


for i in message:
    if 'A' <= i <= 'Z':
        shifted = int(ord(i)) + key
        if shifted > ord("Z"):
            cipher_text += chr(shifted - 26)
        else:
            cipher_text += chr(shifted)
    else:
        cipher_text += i

    
for i in cipher_text:
    if 'A' <= i <= 'Z':
        reshift = (ord(i) - key)
        if reshift < ord("A"):
            origin_text += chr(reshift + 26)
        else:
            origin_text += chr(reshift)
    else:
        origin_text += i

print(cipher_text)
print(origin_text)



#LOWERCASE

message: str = input('Message: ')
key: int = int(input('Key: '))

ciphered_text: str = ''
original_text: str = ''

for i in message:
    if 'a' <= i <= 'z':
        shiftedkey = ord(i) + key
        if shiftedkey > ord('z'):
            ciphered_text += chr(shiftedkey - 26)
        else:
            ciphered_text += chr(shiftedkey)
    else:
        ciphered_text += i

for i in ciphered_text:
    if 'a' <= i <= 'z':
        reshifted = (ord(i) - key)
        if reshifted < ord('a'):
            original_text += chr(reshifted + 26)
        else:
            original_text += chr(reshifted)
    else:
        original_text += i



assert original_text == message 

print(f'Ciphertext: {ciphered_text}')
print(f'Plaintext: {original_text}')