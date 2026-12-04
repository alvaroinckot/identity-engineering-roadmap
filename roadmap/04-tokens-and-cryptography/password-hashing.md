# Password hashing: Argon2id, scrypt, bcrypt & PBKDF2

**TL;DR:** A password hashing function is slow on purpose. It takes the password, a random
per-user salt and a cost setting, and it burns CPU time and, in the better designs, memory,
so that an attacker holding a stolen users table pays that cost for every single guess.
Argon2id is the recommended choice, with scrypt next, bcrypt for legacy systems, and PBKDF2
where FIPS validation is required. Store the salt and the cost settings next to the hash, so
the cost can be raised later by re-hashing at the user's next login.

Argon2 (RFC 9106) has Argon2id as its primary variant, which every implementation must
support. It is built on the BLAKE2b hash function (→
[Hash functions: SHA-2, SHA-3 & BLAKE2](hash-functions-sha-2-sha-3.md)). Its first recommended setting is t=1 iteration, p=4 lanes and 2 GiB of memory with a
128-bit salt; the second, for when less memory is available, is t=3, p=4 and 64 MiB
(Section 4). OWASP publishes lower minimum configurations:
Argon2id with 19 MiB, 2 iterations and parallelism 1; scrypt with N=2^17, r=8, p=1; bcrypt
with a work factor of 10 or more and a 72-byte password limit; PBKDF2-HMAC-SHA-256 with
600,000 iterations. scrypt (RFC 7914) is also memory-hard. PBKDF2 (RFC 8018) takes a salt, an iteration count, an output length and a
pseudorandom function; its only cost setting is the iteration count, so it has no memory cost. NIST SP 800-63B-4 requires
verifiers to store passwords salted and hashed with a suitable password hashing scheme, and
says they should add a keyed hash or encryption step with a secret key stored separately from
the hashes. It applies the same storage rule to look-up secrets, such as recovery codes, that are
shorter than the minimum security strength (112 bits). Salts, peppers and hash upgrades
have their own page (→
[Salting, peppering & layered hashing](salting-peppering-layered-hashing.md)).

## Resources

- [@official@RFC 9106 — Argon2, Section 4: Parameter Choice](https://datatracker.ietf.org/doc/html/rfc9106#section-4)
- [@official@RFC 7914 — The scrypt Password-Based Key Derivation Function](https://datatracker.ietf.org/doc/html/rfc7914)
- [@official@RFC 8018 — PKCS #5: Password-Based Cryptography Specification Version 2.1 (PBKDF2)](https://datatracker.ietf.org/doc/html/rfc8018)
- [@official@NIST SP 800-63B-4 — Authentication and Authenticator Management (password verifier requirements)](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [@article@OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

---

[← Hashing & password storage](hashing-password-storage.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
