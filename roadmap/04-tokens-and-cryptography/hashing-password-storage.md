# Hashing & password storage

**TL;DR:** "Hashing" covers four different tools, and mixing them up is a classic mistake. A
hash function such as SHA-256 gives data a fixed-size fingerprint; it is fast and has no key.
A MAC such as HMAC adds a secret key, so a valid tag shows that someone holding the key made it. A key
derivation function turns one secret into the keys a protocol needs. A password hashing
function is slow on purpose, so a stolen users table cannot be guessed through quickly. If
that table leaks, plaintext passwords work everywhere the same password was reused, and a
fast hash such as SHA-256 is little better. So passwords go through Argon2id, each with its
own random salt, and the cost is raised over time by re-hashing at the user's next login.

The sub-topics take the four in order: the SHA-2 and SHA-3 families and the retirement of
SHA-1, HMAC and HKDF, the memory-hard password functions with their parameters, and the
salts, peppers and layered hashes used around them. The
storage arc runs from plaintext, through fast unsalted hashes, to salted memory-hard hashing
(RFC 9106), with legacy MD5 or SHA-1 stores upgraded at login.

## Resources

- [@official@RFC 9106 — Argon2](https://datatracker.ietf.org/doc/html/rfc9106)
- [@official@NIST FIPS 180-4 — Secure Hash Standard (SHS)](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)
- [@article@OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

---

[← 04 · Tokens & cryptography](README.md) · [Map](../../README.md)
