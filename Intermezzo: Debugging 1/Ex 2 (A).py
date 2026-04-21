# cipher: ['s', 'e', 'c', 'r', 't', 'k', 'y', 'd', 'f', 'g', 'h', 'i', 'j', 'l', 'm', 'n', 'o', 'p', 'q', 'u', 'v', 'w', 'x', 'z', '{']
# string: theswiftfoxjumpedoverthelazydog
# letter: t
# output: E

# The index of t is 4
# Add 65 to 4 = 69
# Call chr(69) = 'E'


def encode(text, key):
    cipher = make_cipher(key)
    # print(f"we set cipher from {cipher}")

    ciphertext_chars = []
    # print("Iterating over the letters in text")
    # print(cipher)
    for i in text:
        # print(f"Letter '{i}'")
        # print(f"iterating from i as {i}")
        # print(f"Cipher index('{i}'): {cipher.index(i)}")
        ciphered_char = chr(65 + cipher.index(i))
        # print(f"ciphered_char is now {ciphered_char}")
        ciphertext_chars.append(ciphered_char)
        # print(f"ciphertext_chars is now updated to {ciphertext_chars}")

    return "".join(ciphertext_chars)


def decode(encrypted, key):
    cipher = make_cipher(key)

    plaintext_chars = []
    for i in encrypted:
        # print(f"Letter i is '{i}'")
        # print(f"Letter ord(i) is {ord(i)}")
        # print(f"Letter (65 - ord(i)) is {(65 - ord(i))}")
        # print(f"Letter cipher[65 - ord(i)] is {cipher [65 - ord(i)]}")
        plain_char = cipher[ord(i) - 65] #Minus is suspicious
        plaintext_chars.append(plain_char)

    return "".join(plaintext_chars)


def make_cipher(key):
    alphabet = [chr(i + 97) for i in range(0, 26)] # <- changed from 98 to 97 and 1 to 0
    # print("Alphabet")
    # print(alphabet)

    # print("Key")
    # print(list(key))
    cipher_with_duplicates = list(key) + alphabet

    # print("With duplicates:")
    # print(cipher_with_duplicates)
    cipher = []
    for i in range(0, len(cipher_with_duplicates)):
        if cipher_with_duplicates[i] not in cipher_with_duplicates[:i]:
            cipher.append(cipher_with_duplicates[i])
    # print("Without duplicates?")
    # print(cipher)

    return cipher

# When you run this file, these next lines will show you the expected
# and actual outputs of the functions above.
print(f"""
 Running: encode("theswiftfoxjumpedoverthelazydog", "secretkey")
Expected: EMBAXNKEKSYOVQTBJSWBDEMBPHZGJSL
  Actual: {encode('theswiftfoxjumpedoverthelazydog', 'secretkey')}
""")

print(f"""
 Running: decode("EMBAXNKEKSYOVQTBJSWBDEMBPHZGJSL", "secretkey")
Expected: theswiftfoxjumpedoverthelazydog
  Actual: {decode('EMBAXNKEKSYOVQTBJSWBDEMBPHZGJSL', 'secretkey')}
""")

