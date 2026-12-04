# Hybrid key exchange in TLS 1.3: RFC 10024

**TL;DR:** A hybrid key exchange runs two key agreements in one TLS handshake, a classical
one (X25519) and a post-quantum one (ML-KEM-768), and feeds both results into the session
keys. An attacker has to break both to read the traffic. This protects today's connections
against being recorded now and decrypted later by a quantum computer, without betting
everything on an algorithm that is only a few years old. Deploying it means upgrading the TLS endpoints, and it needs TLS 1.3.

RFC 10024 (August 2026, Standards Track) defines three hybrid groups for TLS 1.3:
X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024. Each side's key share is the
concatenation of the two components' shares, and the shared secret is the concatenation of
the two shared secrets. This is a PQ/T hybrid in the sense of RFC 9794: at least one
post-quantum and at least one traditional component. NIST describes hybrids as a hedge
against a flaw in one component, notes that they add complexity and are expected to be a
temporary step, and will accommodate hybrid key establishment in FIPS 140 validation
(NIST IR 8547 Section 3.2). Standalone ML-KEM groups for TLS 1.3 are an Informational draft
in the RFC Editor queue, registered with Recommended set to N (draft-ietf-tls-mlkem-11), and
so is ML-DSA for TLS authentication (draft-ietf-tls-mldsa-06). For tokens an agent sends over TLS 1.3, deploying these groups protects bearer tokens and JWE
objects alike in transit.

## Resources

- [@official@RFC 10024 — Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3](https://datatracker.ietf.org/doc/html/rfc10024)
- [@official@RFC 9794 — Terminology for Post-Quantum Traditional Hybrid Schemes](https://datatracker.ietf.org/doc/html/rfc9794)
- [@official@NIST IR 8547 — Transition to Post-Quantum Cryptography Standards, Section 3.2: PQC-Classical Hybrid Protocols](https://csrc.nist.gov/pubs/ir/8547/final)
- [@official@IETF draft — ML-KEM Post-Quantum Key Agreement for TLS 1.3 (draft-ietf-tls-mlkem-11)](https://datatracker.ietf.org/doc/html/draft-ietf-tls-mlkem-11)
- [@official@IETF draft — Use of ML-DSA in TLS 1.3 (draft-ietf-tls-mldsa-06)](https://datatracker.ietf.org/doc/html/draft-ietf-tls-mldsa-06)

---

[← Post-quantum watch](post-quantum-watch.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
