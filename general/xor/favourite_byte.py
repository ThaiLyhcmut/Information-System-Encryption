#!/usr/bin/env python3

def xor_with_byte(data, key_byte):
    """XOR data with a single byte key"""
    return bytes(b ^ key_byte for b in data)

def is_printable_text(data):
    """Check if data contains mostly printable ASCII characters"""
    try:
        text = data.decode('ascii')
        # Check if most characters are printable
        printable_count = sum(1 for c in text if c.isprintable())
        return printable_count >= len(text) * 0.8  # At least 80% printable
    except:
        return False

# Given encrypted data
encrypted_hex = "73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d"

# Convert from hex to bytes
encrypted_data = bytes.fromhex(encrypted_hex)

print(f"Encrypted data (hex): {encrypted_hex}")
print(f"Encrypted data length: {len(encrypted_data)} bytes")
print()

# Try all possible single byte keys (0-255)
print("Trying all possible single byte keys...")
print()

for key in range(256):
    decrypted = xor_with_byte(encrypted_data, key)

    if is_printable_text(decrypted):
        try:
            text = decrypted.decode('ascii')
            print(f"Key {key:3d} (0x{key:02x}): {text}")

            # Check if it looks like a flag
            if "crypto{" in text.lower() or text.isprintable():
                print(f"*** POTENTIAL FLAG with key {key} ***")
                print(f"Decrypted text: {text}")
                print()
        except:
            pass

print("\nManual check for the most likely key:")
# Based on common patterns, let's check some specific keys
common_keys = [ord(' '), ord('A'), ord('a'), 0x20, 0x41, 0x61]

for key in common_keys:
    decrypted = xor_with_byte(encrypted_data, key)
    try:
        text = decrypted.decode('ascii')
        if text.isprintable():
            print(f"Key {key} ('{chr(key)}'): {text}")
    except:
        pass