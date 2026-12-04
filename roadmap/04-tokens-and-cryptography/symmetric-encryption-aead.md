# Symmetric encryption & AEAD: AES-GCM & ChaCha20-Poly1305

**TL;DR:** Symmetric encryption uses the same secret key to encrypt and to decrypt. Modern
designs are AEAD: one operation hides the data and also produces a tag, so a single flipped
bit in the ciphertext makes decryption fail instead of returning garbage. The two you will
meet are AES in GCM mode and ChaCha20-Poly1305. Both take a key, a nonce and the message, and
both require that the same key and nonce are never used twice. In tokens, this is the `enc`
value of an encrypted JWT, such as `A256GCM`.

AES is a block cipher with 128-bit blocks and 128-, 192- or 256-bit keys (FIPS 197). GCM is
the mode that turns it into authenticated encryption with associated data (SP 800-38D).
RFC 5116 defines the AEAD interface and its central rule: each nonce given to distinct
encryptions under one key MUST be distinct. ChaCha20-Poly1305 (RFC 8439) uses a 256-bit key
and a 96-bit nonce and is considerably faster than AES on platforms without AES hardware. JWE
requires the composite `A128CBC-HS256` and `A256CBC-HS512` and also registers AES-GCM
(RFC 7518 Section 5.1). AES-128 defines
NIST's post-quantum category 1 and AES-256 its category 5 (NIST IR 8547 Tables 1 and 6). The
exposure is how the key was agreed (→
[Key agreement & public-key encryption](key-agreement-public-key-encryption.md)).

## Resources

- [@official@NIST FIPS 197 — Advanced Encryption Standard (AES)](https://csrc.nist.gov/pubs/fips/197/final)
- [@official@NIST SP 800-38D — Galois/Counter Mode (GCM) and GMAC](https://csrc.nist.gov/pubs/sp/800/38/d/final)
- [@official@RFC 5116 — An Interface and Algorithms for Authenticated Encryption, Section 2.1: Authenticated Encryption](https://datatracker.ietf.org/doc/html/rfc5116#section-2.1)
- [@official@RFC 8439 — ChaCha20 and Poly1305 for IETF Protocols](https://datatracker.ietf.org/doc/html/rfc8439)
- [@official@RFC 7518 — JSON Web Algorithms (JWA), Section 5.1: "enc" values for JWE](https://datatracker.ietf.org/doc/html/rfc7518#section-5.1)
- [@official@NIST IR 8547 — Transition to Post-Quantum Cryptography Standards (final, October 2026)](https://csrc.nist.gov/pubs/ir/8547/final)

---

[← Encryption & digital signatures](encryption-digital-signatures.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
