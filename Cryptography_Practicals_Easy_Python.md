# Cryptography Practicals in Python (Easy Version)

These are beginner-friendly Python versions of the 10 practicals. The original practicals mention C, Java, HTML and JavaScript, but the code below is Python as requested.

> Run each practical separately in Python 3. Some programs use only the Python standard library. The DES practical uses `pycryptodome`.

## Practical 1: XOR each character of "Hello World" with 0

```python
text = "Hello World"

for ch in text:
    result = ord(ch) ^ 0
    print(chr(result), end="")

print()
```

**Output:** `Hello World`

XOR with 0 leaves each character unchanged.

## Practical 2: AND and XOR each character with 127

```python
text = "Hello World"

print("AND with 127:")
for ch in text:
    print(chr(ord(ch) & 127), end="")
print()

print("XOR with 127:")
for ch in text:
    print(chr(ord(ch) ^ 127), end="")
print()
```

The `ord()` function gets a character's number, and `chr()` converts a number back to a character.

## Practical 3: Caesar Cipher encryption and decryption

```python
def caesar(text, key):
    result = ""

    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - base + key) % 26 + base)
        else:
            result += ch

    return result


message = "HELLO WORLD"
key = 3

encrypted = caesar(message, key)
decrypted = caesar(encrypted, -key)

print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
```

## Practical 4: Substitution Cipher encryption and decryption

This uses a fixed substitution alphabet. Each alphabet letter is replaced by the letter in the same position in the key.

```python
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
key =      "QWERTYUIOPASDFGHJKLZXCVBNM"


def encrypt(text):
    result = ""

    for ch in text.upper():
        if ch in alphabet:
            result += key[alphabet.index(ch)]
        else:
            result += ch

    return result


def decrypt(text):
    result = ""

    for ch in text.upper():
        if ch in key:
            result += alphabet[key.index(ch)]
        else:
            result += ch

    return result


message = "HELLO WORLD"
encrypted = encrypt(message)
decrypted = decrypt(encrypted)

print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
```

## Practical 5: Hill Cipher encryption and decryption (2 x 2)

This is a simple Hill Cipher example using a fixed 2 x 2 key. It works with letters A-Z and pads an odd-length message with `X`.

```python
def hill_encrypt(text):
    text = ''.join(ch for ch in text.upper() if ch.isalpha())

    if len(text) % 2 == 1:
        text += "X"

    result = ""

    for i in range(0, len(text), 2):
        a = ord(text[i]) - 65
        b = ord(text[i + 1]) - 65

        # Key matrix: [3 3]
        #             [2 5]
        x = (3 * a + 3 * b) % 26
        y = (2 * a + 5 * b) % 26

        result += chr(x + 65) + chr(y + 65)

    return result


def hill_decrypt(text):
    result = ""

    # Inverse key matrix modulo 26: [15 17]
    #                                [20  9]
    for i in range(0, len(text), 2):
        a = ord(text[i]) - 65
        b = ord(text[i + 1]) - 65

        x = (15 * a + 17 * b) % 26
        y = (20 * a + 9 * b) % 26

        result += chr(x + 65) + chr(y + 65)

    return result


message = "HELP"
encrypted = hill_encrypt(message)
decrypted = hill_decrypt(encrypted)

print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
```

## Practical 6: DES algorithm logic (using a Python library)

DES is a legacy cipher and is not secure for real-world use. This short example uses the DES implementation from PyCryptodome.

Install the library once:

```bash
python -m pip install pycryptodome
```

Python program:

```python
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

key = b"8bytekey"       # DES key must be 8 bytes
message = b"Hello World"

cipher = DES.new(key, DES.MODE_ECB)

encrypted = cipher.encrypt(pad(message, 8))
print("Encrypted:", encrypted.hex())

decrypted = unpad(cipher.decrypt(encrypted), 8)
print("Decrypted:", decrypted.decode())
```

## Practical 7: RSA Algorithm

This is a small educational RSA example using small numbers. Real RSA uses much larger keys and trusted cryptographic libraries.

```python
# Two prime numbers
p = 61
q = 53

n = p * q
phi = (p - 1) * (q - 1)

e = 17
d = pow(e, -1, phi)  # modular inverse

message = 65

encrypted = pow(message, e, n)
decrypted = pow(encrypted, d, n)

print("Public key:", (e, n))
print("Private key:", (d, n))
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
```

## Practical 8: Diffie-Hellman Key Exchange

Alice and Bob calculate the same shared key without sending the key directly.

```python
# Public values
p = 23
g = 5

# Private values
alice_private = 6
bob_private = 15

# Public values exchanged
alice_public = pow(g, alice_private, p)
bob_public = pow(g, bob_private, p)

# Each side calculates the shared key
alice_key = pow(bob_public, alice_private, p)
bob_key = pow(alice_public, bob_private, p)

print("Alice public:", alice_public)
print("Bob public:", bob_public)
print("Alice shared key:", alice_key)
print("Bob shared key:", bob_key)
```

Both shared keys should be equal.

## Practical 9: SHA-1 message digest

```python
import hashlib

text = "Hello World"

digest = hashlib.sha1(text.encode()).hexdigest()

print("SHA-1:", digest)
```

## Practical 10: MD5 message digest

```python
import hashlib

text = "Hello World"

digest = hashlib.md5(text.encode()).hexdigest()

print("MD5:", digest)
```

> SHA-1 and MD5 are included for learning and compatibility with the practical syllabus. They are not recommended for security-sensitive password storage or modern integrity protection.

## Quick viva points

- **XOR:** A bitwise operation that outputs 1 when the two bits differ.
- **Caesar Cipher:** Shifts each letter by a fixed number of positions.
- **Substitution Cipher:** Replaces each letter with another letter using a fixed mapping.
- **Hill Cipher:** Encrypts letter groups using matrix multiplication modulo 26.
- **DES:** A symmetric block cipher with an 8-byte key format; considered insecure today.
- **RSA:** An asymmetric algorithm using a public key and private key.
- **Diffie-Hellman:** Allows two parties to establish a shared secret over a public channel.
- **SHA-1 / MD5:** Hash functions that produce fixed-length message digests; neither is considered secure for modern security uses.
