#!/usr/bin/env python3

from pwn import *
import json

# Connect to the server
conn = remote('socket.cryptohack.org', 11112)

# Receive all initial messages
for _ in range(3):
    msg = conn.recvline()
    print(msg.decode().strip())

# Create JSON object with buy: flag
request = {"buy": "flag"}
json_request = json.dumps(request)
print(f"\nSending: {json_request}")

# Send the JSON request
conn.sendline(json_request.encode())

# Try to receive response, skipping empty lines
print("\nReceiving response...")
response = conn.recvline()
print(f"First line: {response}")

# If empty, try next line
if response == b'\n':
    response = conn.recvline()
    print(f"Second line: {response}")

# Try to parse as JSON
try:
    json_response = json.loads(response.decode())
    print(f"JSON response: {json_response}")
    if 'flag' in json_response:
        print(f"\n✓ Flag found: {json_response['flag']}")
except Exception as e:
    print(f"Could not parse JSON: {e}")
    print(f"Raw text: {response.decode()}")

conn.close()