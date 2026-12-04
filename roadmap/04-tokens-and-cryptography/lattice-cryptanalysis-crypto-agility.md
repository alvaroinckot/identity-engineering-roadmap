# Lattice cryptanalysis & crypto agility

**TL;DR:** On 30 November 2026 Anthropic released a quantum algorithm that attacks the kind
of math behind ML-KEM and ML-DSA, the two main post-quantum standards. It does not break
them. The independent reviewers who saw the work first say the attack needs vastly more
computation than the attacks already known, and that the algorithms in use today can be
broken with far fewer quantum resources. Their advice is to keep migrating, and to build so
that an algorithm can be swapped quickly. That property is called crypto agility, and it is
the lasting lesson: name algorithms in configuration and metadata, never in code paths you
cannot change.

The Cryptography Incident Review Group (CIRG) statement of 30 November 2026 describes a
quantum, quasi-polynomial-time algorithm for certain module-lattice problems, including some
versions of Ring- and Module-LWE. Its significance is asymptotic: the speedup grows with the
degree of each structured component, while ML-KEM and ML-DSA keep that degree fixed at 256
and raise the rank instead; even 2^1000 quantum operations would be far below the attack's
cost for ML-KEM-512 and ML-DSA-44. No improvement was found in classical attacks, or in
quantum attacks on unstructured lattices. CIRG expects the attack to improve and recommends
four things: continue the transition, choose the highest security level each application can
support, use hybrids that combine different mathematical foundations, and design agile
systems. It also asks NIST to standardize more diverse public-key designs. On 2 December the
NSA told national security system owners to accelerate, and nine companies (Amazon,
Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle) jointly backed the
NIST standards. Agility has long been IETF practice (RFC 7696, BCP 201), and the JWT BCP
requires it of applications (RFC 8725 Section 3.2). For an agent fleet it means one place to
change `alg`, key type and TLS groups for every agent at once.

## Resources

- [@official@CIRG — Initial Assessment of Anthropic's Findings on Lattice Cryptography (30 November 2026)](https://cirg.org/statements/1/)
- [@official@Anthropic — Joint statement on transition to post-quantum cryptography (2 December 2026)](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
- [@official@NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems (2 December 2026)](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
- [@official@RFC 7696 — Guidelines for Cryptographic Algorithm Agility and Selecting Mandatory-to-Implement Algorithms (BCP 201)](https://datatracker.ietf.org/doc/html/rfc7696)
- [@official@RFC 8725 — JWT Best Current Practices, Section 3.2: Use Appropriate Algorithms](https://datatracker.ietf.org/doc/html/rfc8725#section-3.2)
- [@article@Nature — Anthropic releases quantum code-breaking algorithm, but the Internet is safe for now](https://www.nature.com/articles/d41586-026-03913-3)

---

[← Post-quantum watch](post-quantum-watch.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
