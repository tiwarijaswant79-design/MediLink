# System Architecture

## Logical components

1. **MediLink card:** stores a compact encrypted emergency capsule in an NFC-readable format.
2. **Reader application:** validates the envelope, identifies the reader's authorization context, decrypts only if authorized, displays the information, and records an access event.
3. **Offline credential store:** holds scoped credentials provisioned to an authorized reader before connectivity is lost.
4. **Profile service (optional online component):** supports profile updates, card issuance, reader enrollment, and capsule generation.
5. **Key-management component:** creates, wraps, rotates, and revokes data-encryption keys using vetted cryptographic components.
6. **Audit service:** accepts locally recorded access events when connectivity returns.

## Data flow

```mermaid
flowchart LR
    U[Card holder] --> P[Profile setup and consent]
    P --> K[Key management and capsule creation]
    K --> N[NFC card: encrypted capsule]
    N --> R[Authorized reader app]
    R --> C[Local credential and policy check]
    C --> D[Decrypt and validate capsule]
    D --> V[Display source, timestamp, and warnings]
    V --> H[Human responder review]
    R --> A[Local audit event]
    A --> S[Sync audit when online]
    P <--> O[Optional online profile service]
```

## Security boundaries

- The NFC card is an untrusted storage medium. Treat every byte read from it as untrusted input.
- The reader device is a security boundary. A compromised or rooted reader can expose information it is authorized to display.
- Offline credentials create a revocation delay. The product must define a maximum offline validity window and a revalidation policy.
- The online service and key-management system require stronger controls than an ordinary profile database.
- Logs may contain sensitive access metadata and must be protected and minimized.

## Separation of concerns

The physical card should not be responsible for making clinical decisions or proving a person's identity. Its role is to carry an encrypted data envelope. The reader app enforces local authorization and presents data with its provenance and freshness. The responder decides how to use that information.

## Offline-capable path

The offline path should not depend on DNS, an internet API, a cloud-hosted key, or a live authentication server at the moment of emergency access. Required reader credentials and policy material must be provisioned securely beforehand. Offline access must still be constrained by credential expiry, local policy, and audit requirements.

## Interfaces to specify during implementation

- NFC NDEF record type and tag capacity
- Capsule serialization and versioning
- Cryptographic envelope and key wrapping
- Reader enrollment and credential provisioning
- Offline authorization policy
- Local encrypted audit store
- Online profile update and capsule refresh
- Audit synchronization and conflict handling
