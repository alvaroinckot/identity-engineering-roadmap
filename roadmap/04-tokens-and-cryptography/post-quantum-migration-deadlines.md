# Migration deadlines: NIST IR 8547 & EO 14412

**TL;DR:** The post-quantum migration now has dates. NIST will deprecate today's public-key
algorithms (RSA, ECDSA, EdDSA, Diffie-Hellman) after 2030 and disallow them under its
standards after 2035. US federal agencies face earlier dates for their most sensitive
systems: post-quantum key establishment by 31 December 2030 and post-quantum signatures by
31 December 2031. The first step for any team is the same and can start today: an inventory
of where each service signs, encrypts and agrees on keys, and with which algorithm.

NIST IR 8547 was published in final form on 27 October 2026, after a November 2024 draft. It
keeps the 2030 deprecation and 2035 disallowance for quantum-vulnerable signatures and key
establishment, and says the 2030 to 2035 window does not change the earlier federal
deadlines (Sections 4 and 4.1). Those come from Executive Order 14412, "Securing the Nation
Against Advanced Cryptographic Attacks" (signed 22 June 2026), and OMB Memorandum M-26-15:
agencies are to mitigate as much quantum risk as feasible by the end of 2030, with high
value assets and high impact systems on the 2030 and 2031 dates, and to support TLS 1.3 no
later than 2 January 2030. Key establishment comes first because of "harvest now, decrypt
later": encrypted data collected today can be decrypted once the technology matures.
Symmetric algorithms and hash functions with at least 128 bits of security stay; the 112-bit
ones are disallowed in 2030 (Section 4.1.3). On 2 December 2026 the NSA advised owners of
national security systems to accelerate their transition immediately (→
[Lattice cryptanalysis & crypto agility](lattice-cryptanalysis-crypto-agility.md)).

## Resources

- [@official@NIST IR 8547 — Transition to Post-Quantum Cryptography Standards (final, October 2026)](https://csrc.nist.gov/pubs/ir/8547/final)
- [@official@NIST IR 8547 — full text (PDF)](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)
- [@official@Federal Register — Executive Order 14412: Securing the Nation Against Advanced Cryptographic Attacks](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks)
- [@official@NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems (2 December 2026)](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)

---

[← Post-quantum watch](post-quantum-watch.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
