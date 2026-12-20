# NFC Card Format

## Design rule

**Never store readable medical details in an ordinary NFC text record or public URL.** Treat the tag as untrusted, copyable storage.

## Proposed NDEF payload

The implementation may use a versioned MIME-type NDEF record containing a compact encrypted envelope. Exact MIME type, encoding, and field names should be finalized alongside the mobile implementation.

Conceptual envelope fields:

| Field | Purpose |
|---|---|
| `format_version` | Version of the envelope format |
| `cipher` | Approved authenticated-encryption algorithm identifier |
| `key_id` | Identifier for the data key / recipient key version; not a secret |
| `nonce_b64` | Unique nonce for the selected AEAD key |
| `ciphertext_and_tag_b64` | Encrypted emergency-summary bytes plus authentication tag |
| `wrapped_keys` | One or more approved recipient-wrapped data keys, if this scheme is selected |
| `issued_at` | Capsule creation time |
| `expires_at` | Policy expiry or review deadline |
| `issuer_signature` | Optional authenticated issuer statement over canonical envelope metadata |

See `schemas/encrypted-capsule-envelope.schema.json` for a draft structural schema.

## Important NFC considerations

- NFC is a transport mechanism, not an authorization system.
- A tag UID must not be treated as a secret or secure identity credential.
- A tag can be lost, copied, replaced, or tampered with depending on the tag technology.
- Tag capacity varies; test the complete serialized encrypted envelope on the selected tag.
- Use a versioned parser and reject malformed or oversized payloads.
- Do not include personal data in the NDEF URI or tag metadata unless it is intentionally public and approved.

## Tag selection checklist

- Usable NDEF memory capacity
- Supported phone and reader compatibility
- Read/write and locking behavior
- Tamper / clone resistance if required by the threat model
- Durability and card form factor
- Cost and availability
- Lifecycle and replacement process

No specific NFC tag model is assumed in this repository.
