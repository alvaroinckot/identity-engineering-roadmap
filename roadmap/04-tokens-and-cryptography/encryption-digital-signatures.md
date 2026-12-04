# Encryption & digital signatures

**TL;DR:** Three jobs cover almost all the cryptography an identity engineer touches.
Symmetric encryption hides data with one shared key and is fast. Key agreement and public-key
encryption let two parties who share nothing end up with that shared key. A digital signature
lets anyone holding a public key check that a message came from the private key's holder and
was not changed. A typical certificate-authenticated TLS connection does all three: agree on a key, check the
server's signature, then encrypt the traffic. A JWT protected with JWS carries a signature or
a MAC, and an encrypted JWT (JWE) uses content encryption plus a way to deliver or agree on
the content key.

NIST groups its standards the same way: symmetric-key algorithms use a single key for both
directions, while public-key standards cover digital signatures (FIPS 186) and key
establishment (SP 800-56A and SP 800-56B) (NIST IR 8547 Section 2.1). The split decides what a
quantum computer changes. NIST's symmetric primitives with at least 128 bits of classical
security are believed to meet at least its post-quantum category 1, while the public-key
standards are quantum-vulnerable, deprecated after 2030 and disallowed after 2035 (NIST IR 8547 Section 4.1; →
[Post-quantum watch](post-quantum-watch.md)). The sub-topics name the algorithms behind each
job and the token and protocol names they appear under.

## Resources

- [@official@NIST IR 8547 — Transition to Post-Quantum Cryptography Standards (final, October 2026)](https://csrc.nist.gov/pubs/ir/8547/final)
- [@official@RFC 8446 — TLS 1.3, Section 2: Protocol Overview](https://datatracker.ietf.org/doc/html/rfc8446#section-2)
- [@official@RFC 7516 — JSON Web Encryption (JWE), Section 2: Terminology](https://datatracker.ietf.org/doc/html/rfc7516#section-2)

---

[← 04 · Tokens & cryptography](README.md) · [Map](../../README.md)
