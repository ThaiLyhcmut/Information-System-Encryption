#!/usr/bin/env python3

from Crypto.Util.number import bytes_to_long, long_to_bytes
from utils.listener import Listener
import base64
import codecs
import random

FLAG = "crypto{3nc0d3_d3c0d3_3nc0d3}"

ENCODINGS = [
    "base64",
    "hex",
    "rot13",
    "bigint",
    "utf-8",
]

with Listener(port=13377) as listener:
    print("Welcome to the CryptoHack Encoding Challenge")
    print("Can you pass all 100 levels to get the flag?")

    for level in range(100):
        encoding = random.choice(ENCODINGS)

        if level < 20:
            encoded = b"Hello"
        elif level < 40:
            encoded = b"CryptoHack"
        elif level < 60:
            encoded = b"Encoding Challenge"
        elif level < 80:
            encoded = b"Almost there!"
        else:
            encoded = b"Final push!"

        if encoding == "base64":
            encoded = base64.b64encode(encoded).decode()
        elif encoding == "hex":
            encoded = encoded.hex()
        elif encoding == "rot13":
            encoded = codecs.encode(encoded.decode(), 'rot_13')
        elif encoding == "bigint":
            encoded = hex(bytes_to_long(encoded))
        elif encoding == "utf-8":
            encoded = list(encoded)

        print(f"Level {level + 1}/100")
        print(f"Encoding: {encoding}")
        print(f"Encoded: {encoded}")

        answer = input("What is the decoded plaintext? ")

        if encoding == "utf-8":
            expected = str(list(b"Hello" if level < 20 else b"CryptoHack" if level < 40 else b"Encoding Challenge" if level < 60 else b"Almost there!" if level < 80 else b"Final push!"))
            if answer != expected:
                print("Wrong! Try again.")
                break
        else:
            if answer != (b"Hello" if level < 20 else b"CryptoHack" if level < 40 else b"Encoding Challenge" if level < 60 else b"Almost there!" if level < 80 else b"Final push!").decode():
                print("Wrong! Try again.")
                break

        print("Correct!\n")

    else:
        print(f"Congratulations! Here's your flag: {FLAG}")