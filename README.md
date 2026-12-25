# basex

Writes bytes as letters and reads them back, for Foundation programs: Base64, Base32, Base58, Base16,
Ascii85 and their relatives.

- `Encode` writes bytes in an `Alphabet`: `Base16`, `Base32`, `Base32Hex`, `Crockford`, `Base58`,
  `Base64`, `Base64URL`, `Ascii85` or `Z85`.
- `Decode` reads them. It returns nothing for a wrong letter, a size that cannot be or bits that
  belong to no byte, so that no two texts stand for the same bytes. The `=` at the end may be
  missing.

Hexadecimal digits, Base32 and the letters of Crockford are read in both cases. Line ends and blanks
are wrong letters.

## Use

```
dependency basex ^0.1.0 registry foundation
```

```foundation
import basex
import octets

fn link(id octets.Octets) String {
    "https://example.com/" + basex.Encode(id, .Base64URL)
}

fn secret(typed String) Option<octets.Octets> {
    basex.Decode(typed, .Base32)
}
```

The tests compare with the texts of the Python library on 400 inputs. `gen/main.py` writes them.

## License

MIT OR Apache-2.0.
