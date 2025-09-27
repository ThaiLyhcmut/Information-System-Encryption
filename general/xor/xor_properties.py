#!/usr/bin/env python3

def xor_bytes(b1, b2):
    """XOR two byte strings together"""
    return bytes(a ^ b for a, b in zip(b1, b2))

# Given values (in hex)
KEY1_hex = "a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313"
KEY2_XOR_KEY1_hex = "37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e"
KEY2_XOR_KEY3_hex = "c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1"
FLAG_XOR_KEY1_XOR_KEY3_XOR_KEY2_hex = "04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf"

# Convert from hex to bytes
KEY1 = bytes.fromhex(KEY1_hex)
KEY2_XOR_KEY1 = bytes.fromhex(KEY2_XOR_KEY1_hex)
KEY2_XOR_KEY3 = bytes.fromhex(KEY2_XOR_KEY3_hex)
FLAG_XOR_KEY1_XOR_KEY3_XOR_KEY2 = bytes.fromhex(FLAG_XOR_KEY1_XOR_KEY3_XOR_KEY2_hex)

print("Given:")
print(f"KEY1 = {KEY1_hex}")
print(f"KEY2 ^ KEY1 = {KEY2_XOR_KEY1_hex}")
print(f"KEY2 ^ KEY3 = {KEY2_XOR_KEY3_hex}")
print(f"FLAG ^ KEY1 ^ KEY3 ^ KEY2 = {FLAG_XOR_KEY1_XOR_KEY3_XOR_KEY2_hex}")
print()

# Step 1: Get KEY2
# Since KEY2 ^ KEY1 = result, we can get KEY2 by: KEY2 = (KEY2 ^ KEY1) ^ KEY1
# Because KEY1 ^ KEY1 = 0, and KEY2 ^ 0 = KEY2
KEY2 = xor_bytes(KEY2_XOR_KEY1, KEY1)
print(f"KEY2 = (KEY2 ^ KEY1) ^ KEY1 = {KEY2.hex()}")

# Step 2: Get KEY3
# Since KEY2 ^ KEY3 = result, we can get KEY3 by: KEY3 = (KEY2 ^ KEY3) ^ KEY2
KEY3 = xor_bytes(KEY2_XOR_KEY3, KEY2)
print(f"KEY3 = (KEY2 ^ KEY3) ^ KEY2 = {KEY3.hex()}")

# Step 3: Get FLAG
# We have: FLAG ^ KEY1 ^ KEY3 ^ KEY2 = result
# To get FLAG: FLAG = result ^ KEY1 ^ KEY3 ^ KEY2
# But since XOR is associative and commutative, we can rearrange:
# FLAG = result ^ KEY1 ^ KEY2 ^ KEY3

# Method 1: XOR all keys together first, then XOR with result
KEY1_XOR_KEY2_XOR_KEY3 = xor_bytes(xor_bytes(KEY1, KEY2), KEY3)
FLAG = xor_bytes(FLAG_XOR_KEY1_XOR_KEY3_XOR_KEY2, KEY1_XOR_KEY2_XOR_KEY3)

print()
print("Solution:")
print(f"FLAG (hex) = {FLAG.hex()}")
print(f"FLAG (text) = {FLAG.decode('ascii')}")

# Verify using XOR properties
print("\nVerification:")
print("Using XOR properties:")
print("FLAG ^ KEY1 ^ KEY3 ^ KEY2 = result")
print("FLAG = result ^ KEY1 ^ KEY3 ^ KEY2")
print("Because A ^ A = 0 and A ^ 0 = A")
print("FLAG ^ KEY1 ^ KEY3 ^ KEY2 ^ KEY1 ^ KEY3 ^ KEY2 = result ^ KEY1 ^ KEY3 ^ KEY2")
print("FLAG ^ (KEY1 ^ KEY1) ^ (KEY3 ^ KEY3) ^ (KEY2 ^ KEY2) = result ^ KEY1 ^ KEY3 ^ KEY2")
print("FLAG ^ 0 ^ 0 ^ 0 = result ^ KEY1 ^ KEY3 ^ KEY2")
print("FLAG = result ^ KEY1 ^ KEY3 ^ KEY2")