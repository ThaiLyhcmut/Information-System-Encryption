#!/usr/bin/env python3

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

# We know it starts with "crypto{"
known_start = b"crypto{"

# We recovered the key start as "myXORke"
key_start = b"myXORke"

print(f"Key start: {key_start.decode()}")
print()

# Try different possible complete keys
possible_keys = [
    b"myXORkey",    # common key format
    b"myXORke",     # what we have
    b"myXORkeys",   # plural
    b"myXORk",      # shorter
    b"myXOR",       # even shorter
]

for key in possible_keys:
    try:
        decrypted = repeating_key_xor(encrypted_data, key)
        text = decrypted.decode('ascii', errors='ignore')
        print(f"Key: '{key.decode()}' (length {len(key)})")
        print(f"Result: {text}")

        if text.startswith('crypto{') and text.endswith('}') and text.isprintable():
            print("*** VALID FLAG FOUND! ***")
        print()
    except Exception as e:
        print(f"Error with key '{key.decode()}': {e}")
        print()

# Let's also try some variations
print("Trying key length analysis:")
for length in range(3, 15):
    key = key_start[:length]
    if len(key) < length:
        # Pad the key by repeating it
        key = (key * ((length // len(key)) + 1))[:length]

    try:
        decrypted = repeating_key_xor(encrypted_data, key)
        text = decrypted.decode('ascii', errors='ignore')
        if text.startswith('crypto{'):
            print(f"Length {length}, key: '{key.decode('ascii', errors='ignore')}'")
            print(f"Result: {text}")
            if '}' in text and text.count('{') == 1:
                print("*** POTENTIAL FLAG! ***")
            print()
    except:
        pass