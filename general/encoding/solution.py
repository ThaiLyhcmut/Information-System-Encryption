#!/usr/bin/env python3

from pwn import *
import json
import base64
import codecs
from Crypto.Util.number import bytes_to_long, long_to_bytes

def decode_data(encoding_type, encoded_value):
    """Decode data based on the encoding type"""

    if encoding_type == "base64":
        return base64.b64decode(encoded_value).decode('utf-8')

    elif encoding_type == "hex":
        return bytes.fromhex(encoded_value).decode('utf-8')

    elif encoding_type == "rot13":
        return codecs.decode(encoded_value, 'rot_13')

    elif encoding_type == "bigint":
        # Remove '0x' prefix if present
        if encoded_value.startswith('0x'):
            encoded_value = encoded_value[2:]
        return long_to_bytes(int(encoded_value, 16)).decode('utf-8')

    elif encoding_type == "utf-8":
        # Convert list of integers back to string
        return ''.join(chr(b) for b in encoded_value)

    else:
        print(f"Unknown encoding type: {encoding_type}")
        return None

def main():
    # Connect to the server
    r = remote('socket.cryptohack.org', 13377)

    print("[*] Connected to server")

    # Process all 100 levels
    for level in range(100):
        try:
            # Receive the challenge
            line = r.recvline()
            challenge = json.loads(line.decode())

            print(f"\n[Level {level + 1}/100]")
            print(f"Encoding type: {challenge['type']}")
            print(f"Encoded value: {challenge['encoded']}")

            # Decode the value
            decoded = decode_data(challenge['type'], challenge['encoded'])

            if decoded is None:
                print("[!] Failed to decode")
                break

            print(f"Decoded value: {decoded}")

            # Send the response
            response = {"decoded": decoded}
            r.sendline(json.dumps(response).encode())

        except Exception as e:
            print(f"[!] Error: {e}")
            # Try to receive any remaining data
            try:
                remaining = r.recvall(timeout=2).decode()
                print(f"[*] Server response: {remaining}")
            except:
                pass
            break

    # Try to get the flag
    try:
        flag = r.recvline().decode()
        if "flag" in flag.lower() or "crypto{" in flag:
            print(f"\n[+] FLAG FOUND: {flag}")
        else:
            print(f"[*] Final message: {flag}")
    except:
        print("[!] Connection closed")

    r.close()

if __name__ == "__main__":
    main()