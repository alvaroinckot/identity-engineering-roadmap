# Hash functions: SHA-2, SHA-3 & BLAKE2

**TL;DR:** A cryptographic hash function turns any input into a short fixed-size digest, and
nobody should be able to find two inputs with the same digest or work back from a digest to
an input. Identity systems use it everywhere: a signature signs the digest of a token, PKCE
sends the SHA-256 of a secret, and a JWK is often identified by a SHA-256 thumbprint of its required members. Use SHA-2
(SHA-256, SHA-384, SHA-512) or SHA-3. SHA-1 is retired. BLAKE2 is a third family you will
meet inside other tools, most often as the engine of the Argon2 password hash. A plain hash
has no key, so it proves nothing about who produced the data, and it is fast, so it is the
wrong tool for passwords.

FIPS 180-4 specifies the SHA-1 and SHA-2 families. FIPS 202 specifies SHA-3, built on Keccak:
four hash functions (SHA3-224, SHA3-256, SHA3-384, SHA3-512) and two extendable-output
functions (SHAKE128, SHAKE256). NIST retired SHA-1 in December 2022 and will stop using it in
its last remaining specified protocols by 31 December 2030. PKCE's `S256` method is
`BASE64URL-ENCODE(SHA256(ASCII(code_verifier)))` (RFC 7636 Section 4.2; →
[PKCE & OAuth 2.1](../05-identity-protocols/pkce-oauth-2-1.md)), and a JWK thumbprint is a
hash over the key's required members (RFC 7638). Hash functions are much less exposed to
quantum attack than public-key algorithms: NIST uses collision search on SHA-256 as the
definition of its post-quantum security category 2 (NIST IR 8547 Table 1).

BLAKE2 (RFC 7693, an Informational independent submission from November 2015) comes in two
flavors: BLAKE2b, optimized for 64-bit platforms, and BLAKE2s, for 8- to 32-bit platforms. It
can be keyed directly, which makes it a MAC without the HMAC construction (→
[MACs & key derivation: HMAC & HKDF](macs-key-derivation-hmac-hkdf.md)). Argon2 is built on
it: RFC 9106 uses BLAKE2b as its hash function H, and its compression function is based on
the BLAKE2b round function (→ [Password hashing](password-hashing.md)). BLAKE2 is not one of
NIST's hash standards, which are FIPS 180-4 and FIPS 202, so a FIPS-bound system uses SHA-2
or SHA-3 for plain hashing. BLAKE3, its successor, has no RFC; its only IETF document is an
expired individual draft (draft-aumasson-blake3-00).

## Resources

- [@official@NIST FIPS 180-4 — Secure Hash Standard (SHS)](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)
- [@official@NIST FIPS 202 — SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions](https://csrc.nist.gov/pubs/fips/202/final)
- [@official@NIST — NIST Retires SHA-1 Cryptographic Algorithm (December 2022)](https://www.nist.gov/news-events/news/2022/12/nist-retires-sha-1-cryptographic-algorithm)
- [@official@RFC 7693 — The BLAKE2 Cryptographic Hash and Message Authentication Code (MAC)](https://datatracker.ietf.org/doc/html/rfc7693)
- [@official@RFC 9106 — Argon2, Section 3.3: Variable-Length Hash Function H' (built on BLAKE2b)](https://datatracker.ietf.org/doc/html/rfc9106#section-3.3)
- [@official@IETF datatracker — The BLAKE3 Hashing Framework (draft-aumasson-blake3, expired)](https://datatracker.ietf.org/doc/draft-aumasson-blake3/)
- [@official@RFC 7636 — PKCE, Section 4.2: Client Creates the Code Challenge](https://datatracker.ietf.org/doc/html/rfc7636#section-4.2)
- [@official@RFC 7638 — JSON Web Key (JWK) Thumbprint](https://datatracker.ietf.org/doc/html/rfc7638)
- [@official@NIST IR 8547 — Transition to Post-Quantum Cryptography Standards (final, October 2026)](https://csrc.nist.gov/pubs/ir/8547/final)

---

[← Hashing & password storage](hashing-password-storage.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
