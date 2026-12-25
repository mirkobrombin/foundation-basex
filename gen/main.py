"""Writes random bytes in every alphabet with the Python library.

A line has the bytes in hexadecimal digits and then the texts, with tabs between
them. Base58 and Z85 are written out here from their definitions.
"""

import base64
import os
import random

random.seed(5)
HERE = os.path.dirname(os.path.abspath(__file__))
SMALL = "abcdefghijklmnopqrstuvwxyz"
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
Z85 = "0123456789" + SMALL + SMALL.upper() + ".-:+=^!/*?&<>()[]{}@%$#"
CROCKFORD = str.maketrans("ABCDEFGHIJKLMNOPQRSTUV", "ABCDEFGHJKMNPQRSTVWXYZ")


def base58(data):
    number, out = int.from_bytes(data, "big"), ""
    while number:
        number, rest = divmod(number, 58)
        out = B58[rest] + out
    return "1" * (len(data) - len(data.lstrip(b"\0"))) + out


def z85(data):
    if len(data) % 4:
        return ""
    out = ""
    for at in range(0, len(data), 4):
        word = int.from_bytes(data[at : at + 4], "big")
        out += "".join(Z85[word // 85**power % 85] for power in (4, 3, 2, 1, 0))
    return out


with open(os.path.join(HERE, "..", "testdata", "texts.txt"), "w", encoding="ascii") as out:
    for at in range(400):
        data = bytes(random.choice([0, 0, 0, 4, 1])) + random.randbytes(at % 40)
        hexed = base64.b32hexencode(data).decode()
        texts = [
            data.hex(), base64.b32encode(data).decode(), hexed, hexed.rstrip("=").translate(CROCKFORD),
            base58(data), base64.b64encode(data).decode(), base64.urlsafe_b64encode(data).decode().rstrip("="),
            base64.a85encode(data).decode(), z85(data),
        ]
        out.write("\t".join(texts) + "\n")
