# AAuth

**TL;DR:** AAuth (Agent Auth) is a proposed protocol in which an AI agent signs every HTTP
request with its own key instead of presenting a bearer token. It began as an individual
Internet-Draft, and since November 2026 it has its own OpenID Foundation working group; no
working group draft has been published yet. It argues that an OAuth client has no identity of its own, only a `client_id`
that is meaningless at another authorization server. The agent has an identifier of the form
aauth:local@domain bound to a published signing key, and each request carries an RFC 9421 HTTP
Message Signature, so a copied token is useless without the private key. When a user is
involved, a person server confirms the user's identity and consent in an auth token, and an
`act` claim records the chain of delegation.

The agent-native model: the agent is a first-class cryptographic identity that signs each
request (RFC 9421 HTTP Message Signatures, the same primitive as [Web Bot
Auth](bots-on-the-web.md)) instead of bearing a token; in the draft's PS-asserted mode the
person server confirms the user's consent and the `act` claim records upstream delegation,
so delegation is explicit in the protocol. Status matters here. The protocol text is an
individual Internet-Draft (draft-hardt-oauth-aauth-protocol-11, September 2026), not adopted
by the IETF OAuth working group. The OpenID Foundation has chartered an Agent Auth (AAuth)
Working Group, whose scope covers agent identity with proof of possession on every request
and no pre-registration, person identity, authorization across trust domains, agent
governance, delegation, discovery, events and conformance testing; changes to OAuth 2.0,
OpenID Connect and RFC 9421 are out of scope. Its first meeting, on 30 November 2026, was
called to decide on adopting six contributions as working group drafts: AAuth Protocol,
Supervision, Events, Rich Resource Requests (R3), Budgets and HTTP Signature Keys. The
charter projects an Implementer's Draft of AAuth Protocol 1.0 in Q2 2027 and a Final
specification in Q1 2028. As of 4 December 2026 the group's specifications page lists no
drafts, so read AAuth as a proposal with a standards home, not a standard (→
[OpenID Foundation working groups](../13-standards-watch/openid-foundation-working-groups.md)).

## Resources

- [@official@Internet-Draft — AAuth Protocol](https://datatracker.ietf.org/doc/draft-hardt-oauth-aauth-protocol/) (draft-hardt-oauth-aauth-protocol)
- [@official@OpenID Foundation — AAuth Working Group: overview and first-meeting notice](https://openid.net/wg/aauth/)
- [@official@OpenID Foundation — AAuth Working Group charter](https://openid.net/wg/aauth/charter/)
- [@official@OpenID Foundation — AAuth Working Group specifications](https://openid.net/wg/aauth/specifications/)
- [@official@RFC 9421 — HTTP Message Signatures](https://datatracker.ietf.org/doc/html/rfc9421)
- [@official@aauth.dev — AAuth explainer](https://www.aauth.dev/)
- [@article@Christian Posta — Deep Dive: AAuth](https://blog.christianposta.com/exploring-aauth-agent-auth-identity-and-access-management-for-ai-agents/)

---

[← Agent protocols](agent-protocols-mcp-auth-aauth-a2a.md) · [07 · Workload & agent identity](README.md) · [Map](../../README.md)
