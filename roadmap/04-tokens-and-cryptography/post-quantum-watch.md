# Post-quantum watch

**TL;DR:** Post-quantum cryptography is the set of public-key algorithms designed to stay
secure against a quantum computer, and NIST has published standards for it: FIPS 203 ML-KEM for
key establishment, FIPS 204 ML-DSA and FIPS 205 SLH-DSA for digital signatures. Many deployed
signatures and key-establishment mechanisms use algorithms NIST classifies as
quantum-vulnerable. NIST's position is to begin applying the new standards now. Its transition
report, NIST IR 8547, final since October 2026, deprecates quantum-vulnerable algorithms after
2030 and disallows their use under NIST standards and guidelines after 2035, with high-risk systems moving earlier.
Falcon and HQC are still in standardization. The work today is an inventory: know which
algorithms your services sign and encrypt with, and plan their replacement with algorithms
NIST says can be put into use now.

The area moved fast in 2026: an executive order with 2030 and 2031 deadlines, hybrid key
exchange for TLS 1.3 as RFC 10024, ML-DSA for JOSE as RFC 9964, the final NIST IR 8547, and in
the last days of November a published quantum attack on structured lattices that leaves the
standards standing but put crypto agility back at the top of the list. The sub-topics take
each in turn.

## Resources

- [@official@NIST Post-Quantum Cryptography Project](https://csrc.nist.gov/projects/post-quantum-cryptography)
- [@official@NIST IR 8547 — Transition to Post-Quantum Cryptography Standards (final, October 2026)](https://csrc.nist.gov/pubs/ir/8547/final)
- [@official@RFC 9958 — Post-Quantum Cryptography for Engineers](https://datatracker.ietf.org/doc/html/rfc9958)

---

[← 04 · Tokens & cryptography](README.md) · [Map](../../README.md)
