# Security Policy

MediLink is intended to handle sensitive medical information. Do not use this repository starter with real patient data.

## Reporting vulnerabilities

Do not publish exploit details, credentials, private keys, patient information, or sensitive reader-device details in a public issue. Add a private security contact before inviting external security testing.

## Security expectations
- No plaintext medical data on ordinary NFC records.
- No universal shared decryption key.
- No custom cryptography.
- Vetted authenticated encryption and key management.
- Scoped offline reader credentials with bounded validity.
- Visible freshness and expiry indicators.
- Secure local audit storage and later synchronization.
- Secure app storage and appropriate device protection.
- Documented lost-card, lost-reader, key rotation, and incident response processes.

The project has not been security-certified. The schemas and validator are not proof of cryptographic safety.
