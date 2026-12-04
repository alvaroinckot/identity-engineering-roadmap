# Digital signatures: RSA, ECDSA & EdDSA

**TL;DR:** A digital signature is made with a private key and checked with the matching
public key. It shows two things: the signer held the private key, and the message has not
changed since. This is what makes an ID token, a SAML assertion, a certificate or a DPoP
proof believable to a party that shares no secret with the signer. Three families are in use.
RSA has the largest keys and signatures: 256 bytes each at RSA-2048, against 64 for ECDSA on
P-256. ECDSA needs a unique secret value for every signature, generated randomly or derived
deterministically. EdDSA (Ed25519) is compact and deterministic by design.

FIPS 186-5 is NIST's Digital Signature Standard. For RSA, PKCS #1 requires RSASSA-PSS in new
applications and keeps RSASSA-PKCS1-v1_5 for compatibility (RFC 8017 Section 8); in JOSE
those are the `PS*` and `RS*` families, and `RS256` is still the Recommended one (RFC 7518
Section 3.1). EdDSA signatures are deterministic and need no unique random number per signature, and
PureEdDSA, the variant Ed25519 uses, is collision resilient (RFC 8032 Section 1). RFC 6979 gives ECDSA the same determinism,
so that signing does not need access to a source of high-quality randomness. All three are
quantum-vulnerable: NIST deprecates them after 2030 and disallows them after 2035
(NIST IR 8547 Table 2; →
[Post-quantum standards](post-quantum-standards.md)). An agent platform that mints a
proof or a token per request signs at machine rate, so signature size and signing cost become
capacity numbers, and they grow with the post-quantum replacements.

## Resources

- [@official@NIST FIPS 186-5 — Digital Signature Standard (DSS)](https://csrc.nist.gov/pubs/fips/186-5/final)
- [@official@RFC 8017 — PKCS #1: RSA Cryptography Specifications Version 2.2, Section 8: Signature Schemes with Appendix](https://datatracker.ietf.org/doc/html/rfc8017#section-8)
- [@official@RFC 8032 — Edwards-Curve Digital Signature Algorithm (EdDSA)](https://datatracker.ietf.org/doc/html/rfc8032)
- [@official@RFC 6979 — Deterministic Usage of DSA and ECDSA](https://datatracker.ietf.org/doc/html/rfc6979)
- [@official@RFC 7518 — JSON Web Algorithms (JWA), Section 3.1: "alg" values for JWS](https://datatracker.ietf.org/doc/html/rfc7518#section-3.1)
- [@official@NIST IR 8547 — Transition to Post-Quantum Cryptography Standards (final, October 2026)](https://csrc.nist.gov/pubs/ir/8547/final)
- [@official@RFC 9958 — Post-Quantum Cryptography for Engineers, Section 12: comparing PQC against traditional key and signature sizes](https://datatracker.ietf.org/doc/html/rfc9958#section-12)

---

[← Encryption & digital signatures](encryption-digital-signatures.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
