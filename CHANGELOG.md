# Changelog

Each release is a tagged snapshot of the roadmap, named by date: `YYYY.MM`, and `YYYY.MM.N`
for a further release in the same month. The newest release is first. A change that is merged
but not yet released sits under `## Unreleased` at the top. The same notes are published on
the [releases page](https://github.com/alvaroinckot/identity-engineering-roadmap/releases).

## 2026.12 (4 December 2026)

14 areas, 87 topics, 69 sub-topics.

### Added

- **04 · Tokens & cryptography:** a new topic, Encryption & digital signatures, with
  sub-topics for symmetric encryption and AEAD, key agreement and public-key encryption, and
  digital signatures.
- **04 · Tokens & cryptography:** sub-topics under Hashing & password storage for hash
  functions (SHA-2, SHA-3 and BLAKE2), MACs and key derivation (HMAC, HKDF), password hashing
  (Argon2id, scrypt, bcrypt, PBKDF2), and salting, peppering and layered hashing.
- **04 · Tokens & cryptography:** a JOSE algorithms sub-topic under JWT, JWS, JWE & JWK.
- **04 · Tokens & cryptography:** sub-topics under Post-quantum watch for the post-quantum
  standards (FIPS 203, 204 and 205), hybrid key exchange in TLS, post-quantum tokens and
  certificates, the migration deadlines (NIST IR 8547 and Executive Order 14412), and lattice
  cryptanalysis and crypto agility.
- **13 · The practice:** sub-topics under Working groups to watch, one for the OpenID
  Foundation working groups and one for the IETF working groups.

### Changed

- **07 · Workload & agent identity:** AAuth now records its OpenID Foundation working group,
  chartered in November 2026.
- **08 · Delegation & impersonation:** the call chains topic links the Identity Continuation
  Assertion draft.
- **04 · Tokens & cryptography:** Hashing & password storage and Post-quantum watch are now
  overviews of their sub-topics. Post-quantum watch cites the final NIST IR 8547.

## 2026.11 (13 November 2026)

14 areas, 86 topics, 54 sub-topics.

### Added

- **07 · Workload & agent identity:** a new topic, the Workload Authorization Grant (WAG).
- **07 · Workload & agent identity:** sub-topics under WIMSE for the architecture and
  identifiers, workload credentials, workload-to-workload authentication, and AIMS.
- **07 · Workload & agent identity:** sub-topics under Cross-app access (XAA) for MCP
  Enterprise-Managed Authorization and the Identity Continuation Assertion.

### Changed

- **07 · Workload & agent identity:** Cross-app access (XAA) is updated to ID-JAG -06.
- **13 · The practice:** Working groups to watch reflects the state of the WIMSE drafts.

## 2026.09 (17 September 2026)

14 areas, 85 topics, 48 sub-topics.

The first public version of the roadmap.
