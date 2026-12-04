# JOSE algorithms: alg, enc & fully-specified identifiers

**TL;DR:** A JWT does not pick its own cryptography: a short string in the header names it.
In a signed token, `alg` says how it was signed: `HS256` is HMAC with SHA-256, `RS256` is RSA
PKCS #1 v1.5 with SHA-256, `PS256` is RSA-PSS, `ES256` is ECDSA on P-256, and `none` means no
signature at all. In an encrypted token, `alg` says how the content key reaches the recipient
(`RSA-OAEP`, `ECDH-ES`, `A256KW`, `dir`) and `enc` says how the content is encrypted
(`A256GCM`, `A128CBC-HS256`). The verifier must decide which names it accepts; it must never
let the token decide.

RFC 7518 registers the names and their implementation requirements: `HS256` is Required,
`RS256` Recommended, `ES256` Recommended+, the `PS*` family and `none` Optional; for JWE,
`RSA1_5` is Recommended- and `RSA-OAEP` and `ECDH-ES` Recommended+ (Sections 3.1 and 4.1).
The JWT BCP requires a library to let the caller fix the allowed set, to use each key with
exactly one algorithm, and to be built for cryptographic agility (RFC 8725 Sections 3.1 and
3.2). RFC 9864 (October 2025) separates fully-specified names, which fix curve and hash, from
polymorphic ones, which need the key to finish the job. It deprecates the polymorphic `EdDSA`
and registers `Ed25519` and `Ed448`, so a server can advertise exactly what it supports. New
families arrive the same way: RFC 9964 adds `ML-DSA-44`, `ML-DSA-65` and `ML-DSA-87` (→
[Post-quantum tokens & certificates](post-quantum-tokens-certificates.md)). An agent that
talks to many issuers reads these names from metadata, so an allow-list per issuer is the
control.

## Resources

- [@official@RFC 7518 — JSON Web Algorithms (JWA), Section 3.1: "alg" values for JWS](https://datatracker.ietf.org/doc/html/rfc7518#section-3.1)
- [@official@RFC 7518 — JSON Web Algorithms (JWA), Section 4.1: "alg" values for JWE](https://datatracker.ietf.org/doc/html/rfc7518#section-4.1)
- [@official@RFC 8725 — JWT Best Current Practices, Section 3.1: Perform Algorithm Verification](https://datatracker.ietf.org/doc/html/rfc8725#section-3.1)
- [@official@RFC 9864 — Fully-Specified Algorithms for JOSE and COSE](https://datatracker.ietf.org/doc/html/rfc9864)
- [@official@RFC 8037 — CFRG Elliptic Curve ECDH and Signatures in JOSE](https://datatracker.ietf.org/doc/html/rfc8037)
- [@official@IANA — JSON Web Signature and Encryption Algorithms registry](https://www.iana.org/assignments/jose/jose.xhtml#web-signature-encryption-algorithms)

---

[← JWT: JWS, JWE, JWK](jwt-jws-jwe-jwk.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
