#!/usr/bin/env python3

def xor_string_with_key(text, key):
    """XOR each character in the string with the given key"""
    result = ""
    for char in text:
        # Get the Unicode value of the character
        char_value = ord(char)
        # XOR with the key
        xored_value = char_value ^ key
        # Convert back to character
        result += chr(xored_value)
    return result

# Given string
label = "label"

# XOR with 13
key = 13

# Calculate the result
new_string = xor_string_with_key(label, key)

print(f"Original string: {label}")
print(f"XOR key: {key}")
print(f"Result: {new_string}")
print(f"\nFlag: crypto{{{new_string}}}")

# Let's also show the step-by-step process
print("\n--- Step by step ---")
for char in label:
    char_value = ord(char)
    xored_value = char_value ^ key
    new_char = chr(xored_value)
    print(f"'{char}' (ASCII {char_value:3d} = {char_value:08b}) XOR {key:08b} = {xored_value:08b} ({xored_value:3d}) = '{new_char}'")