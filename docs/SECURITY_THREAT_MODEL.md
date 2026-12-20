# Security Threat Model

MediLink handles sensitive medical information. Security must be designed before real data is used.

## Assets to protect

- Emergency-summary contents
- Cardholder identity and profile association
- Encryption and reader credentials
- Consent and access-policy state
- Reader-device integrity
- Access logs and synchronization metadata
- Online profile and account recovery mechanisms

## Threats and controls

| Threat | Example | Required design response |
|---|---|---|
| Lost card | Another person taps the card | Encrypted payload; no plaintext medical data; replacement and revocation process |
| Unauthorized reader | Unapproved phone attempts access | Reader enrollment, scoped credentials, local authorization |
| Card cloning | NFC data copied to another tag | Do not rely on UID; signed/versioned envelope; assess secure-tag options |
| Payload tampering | Attacker modifies fields | Authenticated encryption and issuer authenticity checks |
| Reader compromise | Device malware extracts keys or data | Secure storage, device policy, short credential life, incident response |
| Shared-key compromise | One leaked key exposes many profiles | Avoid universal keys; scoped keys and rotation |
| Stale information | Old allergy or medication details displayed | Last-confirmed timestamp, expiry rules, prominent stale warning |
| Offline revocation gap | Lost reader remains disconnected | Bounded offline credential life and explicit residual-risk policy |
| Audit manipulation | Access logs altered or removed | Protected append-oriented local logging and later server verification |
| Data over-collection | Too much history copied to card | Data minimization and field-by-field consent |
| Shoulder surfing | Nearby person sees the screen | Minimize display, privacy mode, screen timeout |
| Backup leakage | Exported profile exposed | Encryption at rest, strict access controls, retention limits |

## Cryptographic requirements

- Use established, reviewed cryptographic libraries and platform key stores.
- Do not implement encryption algorithms yourself.
- Use authenticated encryption and correct nonce management.
- Use per-profile or otherwise tightly scoped data keys.
- Define key creation, distribution, rotation, recovery, revocation, and destruction.
- Protect issuer authenticity separately from confidentiality where required.
- Ensure malformed inputs fail closed.

The schema and example in this repository do not constitute a cryptographic implementation or security certification.

## Offline-specific residual risks

An offline reader cannot receive real-time revocations or profile updates. This risk cannot be removed by encryption alone. It must be limited through credential expiry, trusted-device governance, visible freshness warnings, and an explicit operating policy.

## Security review gates

Before a real pilot:
- Independent review of the cryptographic envelope and key-management design
- Mobile application and secure-storage review
- NFC cloning, tampering, replay, and malformed-payload tests
- Lost-device and lost-card exercises
- Offline expiry and revocation tests
- Access-log integrity review
- Incident response and card replacement procedure
