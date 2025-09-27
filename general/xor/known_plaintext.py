#!/usr/bin/env python3

def xor_bytes(data1, data2):
    """XOR two byte arrays together"""
    return bytes(a ^ b for a, b in zip(data1, data2))

def recover_key_from_known_plaintext(ciphertext, known_plaintext):
    """Recover XOR key from known plaintext"""
    return xor_bytes(ciphertext, known_plaintext)

def repeating_key_xor(data, key):
    """XOR data with a repeating key"""
    result = []
    key_len = len(key)
    for i, byte in enumerate(data):
        result.append(byte ^ key[i % key_len])
    return bytes(result)

# Given encrypted data
encrypted_hex = "0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104"
encrypted_data = bytes.fromhex(encrypted_hex)

print(f"Encrypted data (hex): {encrypted_hex}")
print(f"Encrypted data length: {len(encrypted_data)} bytes")
print()

# We know the flag format starts with "crypto{"
known_start = b"crypto{"

print(f"Known plaintext start: {known_start}")
print(f"Known plaintext (hex): {known_start.hex()}")
print()

# Recover the key from the beginning
key_start = recover_key_from_known_plaintext(encrypted_data[:len(known_start)], known_start)
print(f"Key start (from crypto{{): {key_start}")
print(f"Key start (hex): {key_start.hex()}")
print(f"Key start (ascii): {key_start.decode('ascii', errors='ignore')}")
print()

# The key might be repeating. Let's try different key lengths
print("Trying different key lengths:")
for key_length in range(1, 20):
    key = key_start[:key_length]

    # Try to decrypt with this key length
    decrypted = repeating_key_xor(encrypted_data, key)

    try:
        text = decrypted.decode('ascii')
        if text.startswith('crypto{') and text.endswith('}'):
            print(f"Key length {key_length}: '{key.decode('ascii', errors='ignore')}'")
            print(f"Key (hex): {key.hex()}")
            print(f"Decrypted: {text}")
            print("*** FOUND FLAG! ***")
            break
        elif text.startswith('crypto{') and text.isprintable():
            print(f"Key length {key_length}: '{key.decode('ascii', errors='ignore')}'")
            print(f"Decrypted: {text}")
    except:
        pass

print()
print("Let's also try assuming the key is the full recovered bytes:")
# Try using the full recovered key start
try:
    full_key = key_start
    decrypted_full = repeating_key_xor(encrypted_data, full_key)
    text_full = decrypted_full.decode('ascii')
    print(f"With full key '{full_key.decode('ascii', errors='ignore')}': {text_full}")
except Exception as e:
    print(f"Error with full key: {e}")

print()
print("Manual analysis of the pattern:")
# Let's look at the pattern in the encrypted data
print("Encrypted data broken into 7-byte chunks (length of 'crypto{'):")
for i in range(0, len(encrypted_data), 7):
    chunk = encrypted_data[i:i+7]
    print(f"Chunk {i//7}: {chunk.hex()}")