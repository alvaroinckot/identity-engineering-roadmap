# 04 · Tokens & cryptography

The material: what a token is made of, and the working cryptography an identity engineer
needs (knowledge, not math).

## Topics

1. [JWT: JWS, JWE, JWK](jwt-jws-jwe-jwk.md)
   1. [JOSE algorithms: alg, enc & fully-specified identifiers](jose-algorithms.md)
2. [JWT validation pitfalls & BCP](jwt-validation-pitfalls-bcp.md)
3. [How JWT was born](how-jwt-was-born.md)
4. [Hashing & password storage](hashing-password-storage.md)
   1. [Hash functions: SHA-2, SHA-3 & BLAKE2](hash-functions-sha-2-sha-3.md)
   2. [MACs & key derivation: HMAC & HKDF](macs-key-derivation-hmac-hkdf.md)
   3. [Password hashing: Argon2id, scrypt, bcrypt & PBKDF2](password-hashing.md)
   4. [Salting, peppering & layered hashing](salting-peppering-layered-hashing.md)
5. [Encryption & digital signatures](encryption-digital-signatures.md)
   1. [Symmetric encryption & AEAD: AES-GCM & ChaCha20-Poly1305](symmetric-encryption-aead.md)
   2. [Key agreement & public-key encryption: ECDH, RSA-OAEP & HPKE](key-agreement-public-key-encryption.md)
   3. [Digital signatures: RSA, ECDSA & EdDSA](digital-signatures.md)
6. [Keys, certificates & PKI](keys-certificates-pki.md)
7. [Post-quantum watch](post-quantum-watch.md)
   1. [Post-quantum standards: ML-KEM, ML-DSA & SLH-DSA](post-quantum-standards.md)
   2. [Hybrid key exchange in TLS 1.3: RFC 10024](hybrid-key-exchange-tls.md)
   3. [Post-quantum tokens & certificates: JOSE, COSE & X.509](post-quantum-tokens-certificates.md)
   4. [Migration deadlines: NIST IR 8547 & EO 14412](post-quantum-migration-deadlines.md)
   5. [Lattice cryptanalysis & crypto agility](lattice-cryptanalysis-crypto-agility.md)

## What AI agents change

Agents mint and consume tokens at machine rate across many services. Key rotation and audience
discipline stop being nice-to-haves; binding the token to its holder is OAuth's job
(→ [05](../05-identity-protocols/sender-constrained-tokens.md)). The post-quantum migration
adds a third: every agent's algorithms must be changeable from one place.

---

[← Map](../../README.md)
