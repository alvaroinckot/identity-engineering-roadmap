# Post-quantum standards: ML-KEM, ML-DSA & SLH-DSA

**TL;DR:** NIST published three post-quantum standards on 13 August 2024, and they are the
replacements for today's public-key algorithms. ML-KEM (FIPS 203) establishes a shared
secret key and takes over from Diffie-Hellman and RSA encryption. ML-DSA (FIPS 204) is the
general-purpose signature and takes over from RSA, ECDSA and EdDSA. SLH-DSA (FIPS 205) is a
second signature built only on hash functions, kept as a conservative backup. All three work
on ordinary computers. What changes for an engineer is size: keys and signatures are
kilobytes where they used to be tens of bytes.

ML-KEM is a key-encapsulation mechanism whose security rests on the Module Learning with
Errors problem, with three parameter sets in order of increasing strength: ML-KEM-512,
ML-KEM-768 and ML-KEM-1024 (FIPS 203). ML-DSA comes as ML-DSA-44, ML-DSA-65 and ML-DSA-87
(FIPS 204), and SLH-DSA is based on SPHINCS+ (FIPS 205). An ML-KEM-768 public key is 1184
bytes and its ciphertext 1088; an ML-DSA-65 public key is 1952 bytes and its signature 3309;
an SLH-DSA signature at the lowest level is 7856 bytes in the small variant and 17088 in the
fast one (RFC 9958 Section 11). NIST is also developing a FIPS for a signature derived from
Falcon and one for HQC-KEM, selected in March 2025 as an alternative to ML-KEM, and in May
2026 it advanced nine additional signature candidates to a third round (NIST IR 8610). ML-KEM
and ML-DSA are both structured-lattice schemes, which is why the backups matter (→
[Lattice cryptanalysis & crypto agility](lattice-cryptanalysis-crypto-agility.md)).

## Resources

- [@official@NIST FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM)](https://csrc.nist.gov/pubs/fips/203/final)
- [@official@NIST FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA)](https://csrc.nist.gov/pubs/fips/204/final)
- [@official@NIST FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA)](https://csrc.nist.gov/pubs/fips/205/final)
- [@official@RFC 9958 — Post-Quantum Cryptography for Engineers](https://datatracker.ietf.org/doc/html/rfc9958)
- [@official@NIST — Post-Quantum Cryptography project: standards and ongoing standardization](https://csrc.nist.gov/projects/post-quantum-cryptography)
- [@official@NIST — Post-Quantum Cryptography project: news and updates](https://csrc.nist.gov/projects/post-quantum-cryptography/news)

---

[← Post-quantum watch](post-quantum-watch.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
