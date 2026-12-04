# Salting, peppering & layered hashing

**TL;DR:** Three techniques sit around a password hash. A salt is a random value, unique per
password and stored next to the hash; it forces an attacker to crack each hash separately and
makes precomputed tables useless. A pepper is a secret shared by all passwords and kept
outside the database, in a vault or HSM, so a stolen database alone cannot be cracked.
Layered hashing ("double hashing") feeds one hash into another, for example
`bcrypt(md5(password))`. It is useful for upgrading an old password store without waiting for
users to log in, and it is dangerous as a general habit: if an attacker already holds a leaked fast hash of the same password, wrapping that fast
hash in a slow one leaves the result only as strong as the fast one.

NIST SP 800-63B-4 requires a salt of at least 32 bits, chosen to minimize collisions, stored
with the hash, and recommends storing a reference to the scheme and cost factor so hashes can
migrate; RFC 9106 recommends a 16-byte salt for Argon2. For the pepper, SP 800-63B-4 says
verifiers should add a keyed hashing or encryption step with a secret key that is generated
by an approved random bit generator, stored separately from the hashes, and ideally held in
an HSM or TEE; with it, brute force is impractical while the key stays secret. OWASP
describes two forms: a pre-hashing pepper mixed into the password before the password hash,
and a post-hashing pepper used as an HMAC key over the result. Argon2 has an optional secret
value K as an input for this (RFC 9106 Section 3.1). A pepper cannot be changed without the
user's password, so a compromised pepper means forced resets.

On layering, OWASP's current guidance is specific. Pre-hashing a password with a fast hash
before bcrypt, done to get past bcrypt's 72-byte input limit, is dangerous for two reasons:
null bytes in the raw digest truncate the input, and "password shucking" lets an attacker who
holds a leaked fast hash of the same password test it directly, so `bcrypt(base64(sha512(p)))`
is only as strong as SHA-512. If bcrypt must be pre-hashed, use
`bcrypt(base64(hmac-sha384(password, pepper)))` with the pepper outside the database. For
legacy stores, wrapping the existing hashes, as in `bcrypt(md5(password))`, avoids needing the
original password but can make hashes easier to crack, so each one is replaced by a direct
hash at the user's next login. PBKDF2 with HMAC already pre-hashes any password longer than
the hash's block size. Storing algorithm and parameters with each hash, in a format such as
the PHC string format, is what makes a mixed, migrating store workable (→
[Password hashing](password-hashing.md)).

## Resources

- [@official@NIST SP 800-63B-4 — Password Verifiers (salt, cost factor and secret-key requirements)](https://pages.nist.gov/800-63-4/sp800-63b.html#passwordver)
- [@official@RFC 9106 — Argon2, Section 3.1: Argon2 Inputs and Outputs (salt S, secret value K)](https://datatracker.ietf.org/doc/html/rfc9106#section-3.1)
- [@article@OWASP Password Storage Cheat Sheet — Salting, Peppering, Pre-Hashing Passwords with bcrypt, Upgrading Legacy Hashes](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html#methods-for-enhancing-password-storage)
- [@official@IETF draft — Best practices for SASL password hashing and storage (draft-ietf-kitten-password-storage-13)](https://datatracker.ietf.org/doc/html/draft-ietf-kitten-password-storage-13)
- [@official@C2SP — PHC Strings (the PHC string format specification)](https://c2sp.org/phc-strings)

---

[← Hashing & password storage](hashing-password-storage.md) · [04 · Tokens & cryptography](README.md) · [Map](../../README.md)
