# Post-quantum tokens & certificates: JOSE, COSE & X.509

**TL;DR:** Tokens and certificates are signed, so they need post-quantum signatures too, and
the standards for that now exist. A JWT can be signed with ML-DSA: the header says
`"alg": "ML-DSA-44"` and the key is published as a JWK with `"kty": "AKP"`. Certificates
can carry ML-DSA, SLH-DSA and ML-KEM keys. The cost is size. An ML-DSA-44 signature is 2420
bytes before base64url encoding, where an ES256 signature is 64 (RFC 7518 Section 3.4), so
tokens that travel in HTTP headers get much larger.

RFC 9964 (May 2026) registers `ML-DSA-44`, `ML-DSA-65` and `ML-DSA-87` for JOSE and COSE and
introduces the Algorithm Key Pair (`AKP`) key type, in which `alg` is required on every key.
SLH-DSA for JOSE and COSE is still a draft in IESG processing
(draft-ietf-cose-sphincs-plus-11), and composite signatures for JOSE and COSE are a working
group draft (draft-ietf-jose-pq-composite-sigs-07). For certificates, RFC 9881 defines
algorithm identifiers for ML-DSA in X.509 and allows only the pure variant, not HashML-DSA;
RFC 9909 does the same for SLH-DSA and RFC 9935 for ML-KEM. RFC 10073 (November 2026) defines
Composite ML-DSA, which pairs ML-DSA with RSA, ECDSA, Ed25519 or Ed448 in one certificate
signature for operators who want protection against a break in ML-DSA. Token signatures
usually live only briefly between signing and verifying, but the infrastructure behind them
relies on long-lived root keys that are hard to replace, and those set the schedule
(RFC 9958 Section 7).

## Resources

- [@official@RFC 9964 — ML-DSA for JOSE and COSE](https://datatracker.ietf.org/doc/html/rfc9964)
- [@official@RFC 9881 — Internet X.509 PKI: Algorithm Identifiers for ML-DSA](https://datatracker.ietf.org/doc/html/rfc9881)
- [@official@RFC 9909 — Internet X.509 PKI: Algorithm Identifiers for SLH-DSA](https://datatracker.ietf.org/doc/html/rfc9909)
- [@official@RFC 9935 — Internet X.509 PKI: Algorithm Identifiers for ML-KEM](https://datatracker.ietf.org/doc/html/rfc9935)
- [@official@RFC 10073 — Composite ML-DSA for Use in X.509 Public Key Infrastructure](https://datatracker.ietf.org/doc/html/rfc10073)
- [@official@RFC 9958 — Post-Quantum Cryptography for Engineers, Section 7: Timeline for Transition](https://datatracker.ietf.org/doc/html/rfc9958#section-7)
- [@official@IETF draft — SLH-DSA for JOSE and COSE (draft-ietf-cose-sphincs-plus-11)](https://datatracker.ietf.org/doc/html/draft-ietf-cose-sphincs-plus-11)
- [@official@IETF draft — PQ/T Hybrid Composite Signatures for JOSE and COSE (draft-ietf-jose-pq-composite-sigs-07)](https://datatracker.ietf.org/doc/html/draft-ietf-jose-pq-composite-sigs-07)
- [@official@RFC 7518 — JSON Web Algorithms (JWA), Section 3.4: Digital Signature with ECDSA](https://datatracker.ietf.org/doc/html/rfc7518#section-3.4)

---

[← Post-quantum watch](post-quantum-watch.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
