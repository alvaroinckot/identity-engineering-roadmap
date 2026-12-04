# MACs & key derivation: HMAC & HKDF

**TL;DR:** A message authentication code (MAC) is a short tag computed over a message with a secret
key. Anyone holding the key can compute the tag and check it, so a valid tag shows the message
came from someone holding the key and was not changed. HMAC is the construction that builds a
MAC from a hash function, and
`HS256` in a JWT is HMAC with SHA-256. Because the same key both creates and checks the tag,
every verifier can also mint tokens; that is why a private-key signature is often preferred
when the verifier is a different party from the issuer. A key derivation function (KDF) such as HKDF turns one
secret into the separate keys a protocol needs.

HMAC is defined in RFC 2104 and FIPS 198-1 and works with any approved iterative hash
function. RFC 7518 makes `HS256` the one Required JWS algorithm (Section 3.1), and the JWT BCP
forbids using a human-memorizable password directly as its key (RFC 8725 Section 3.5). HKDF
(RFC 5869) follows the extract-then-expand paradigm: extract a pseudorandom key from input
keying material, then expand it into as many output keys as needed. It is the step that turns
a key-agreement result into session keys (→
[Key agreement & public-key encryption](key-agreement-public-key-encryption.md)). A
password is low-entropy input and needs a deliberately slow function instead (→
[Password hashing](password-hashing.md)).

## Resources

- [@official@RFC 2104 — HMAC: Keyed-Hashing for Message Authentication](https://datatracker.ietf.org/doc/html/rfc2104)
- [@official@NIST FIPS 198-1 — The Keyed-Hash Message Authentication Code (HMAC)](https://csrc.nist.gov/pubs/fips/198-1/final)
- [@official@RFC 5869 — HMAC-based Extract-and-Expand Key Derivation Function (HKDF)](https://datatracker.ietf.org/doc/html/rfc5869)
- [@official@RFC 8725 — JWT Best Current Practices, Section 3.5: Ensure Cryptographic Keys Have Sufficient Entropy](https://datatracker.ietf.org/doc/html/rfc8725#section-3.5)

---

[← Hashing & password storage](hashing-password-storage.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
