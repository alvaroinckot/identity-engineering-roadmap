# Key agreement & public-key encryption: ECDH, RSA-OAEP & HPKE

**TL;DR:** Symmetric encryption needs a shared secret key, and two parties who have never met do not
have one. In key agreement (Diffie-Hellman), each side sends a public value and both compute
the same secret; X25519 and ECDH on P-256 are examples. In public-key encryption,
the sender locks a small secret under the recipient's public key, classically with RSA. HPKE
packages the modern recipe: agree on a secret, derive a key, then encrypt with an AEAD. The classical algorithms named here rest on math a large quantum computer could break, so
they are being replaced; HPKE itself can also be instantiated with a post-quantum KEM.

RFC 7748 defines the X25519 and X448 Diffie-Hellman functions. TLS 1.3 removed static RSA and
static Diffie-Hellman, so every public-key key exchange it offers is ephemeral and gives
forward secrecy (RFC 8446 Section 1.2). For RSA encryption, PKCS #1 requires RSAES-OAEP for
new applications and keeps RSAES-PKCS1-v1_5 only for compatibility (RFC 8017 Section 7). JWE
mirrors that: `RSA1_5` is Recommended-, `RSA-OAEP` and `ECDH-ES` are Recommended+ (RFC 7518
Section 4.1). HPKE (RFC 9180) works for any combination of a KEM, a KDF and an AEAD, and a
JWE profile of it is in the RFC Editor queue (draft-ietf-jose-hpke-encrypt-22). NIST
deprecates these quantum-vulnerable key-establishment schemes after 2030 and disallows them
after 2035, and calls "harvest now, decrypt later" one of the main reasons the transition is
urgent: traffic recorded today can be decrypted once the key agreement falls (NIST IR 8547; →
[Hybrid key exchange in TLS 1.3](hybrid-key-exchange-tls.md)).

## Resources

- [@official@RFC 7748 — Elliptic Curves for Security (X25519 and X448)](https://datatracker.ietf.org/doc/html/rfc7748)
- [@official@RFC 8017 — PKCS #1: RSA Cryptography Specifications Version 2.2, Section 7: Encryption Schemes](https://datatracker.ietf.org/doc/html/rfc8017#section-7)
- [@official@RFC 9180 — Hybrid Public Key Encryption (HPKE)](https://datatracker.ietf.org/doc/html/rfc9180)
- [@official@RFC 8446 — TLS 1.3, Section 1.2: Major Differences from TLS 1.2](https://datatracker.ietf.org/doc/html/rfc8446#section-1.2)
- [@official@IETF draft — Use of HPKE with JSON Web Encryption (draft-ietf-jose-hpke-encrypt-22)](https://datatracker.ietf.org/doc/html/draft-ietf-jose-hpke-encrypt-22)
- [@official@NIST SP 800-56A Rev. 3 — Pair-Wise Key-Establishment Schemes Using Discrete Logarithm Cryptography](https://csrc.nist.gov/pubs/sp/800/56/a/r3/final)
- [@official@NIST IR 8547 — Transition to Post-Quantum Cryptography Standards (final, October 2026)](https://csrc.nist.gov/pubs/ir/8547/final)
- [@official@IETF datatracker — Use of HPKE with JSON Web Encryption: status](https://datatracker.ietf.org/doc/draft-ietf-jose-hpke-encrypt/)

---

[← Encryption & digital signatures](encryption-digital-signatures.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
