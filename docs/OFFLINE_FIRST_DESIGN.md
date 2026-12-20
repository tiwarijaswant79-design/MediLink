# Offline-First Design

Offline access is MediLink's central differentiator. This document describes the intended behavior and the engineering trade-offs that must be tested.

## What must work without internet

At minimum, an authorized reader that has been provisioned before losing connectivity must be able to:

1. Read the NFC capsule.
2. Validate its format and cryptographic integrity.
3. Check its local credential and policy state.
4. Decrypt the limited emergency summary.
5. Show the profile's last-confirmed time and any expiry or stale-data warning.
6. Record a local audit event for later synchronization.

No live cloud lookup should be required for this defined offline path.

## Proposed capsule approach

- Serialize a compact emergency summary.
- Encrypt the summary using a vetted authenticated-encryption library (for example, AES-256-GCM, subject to security review and platform support).
- Use a unique data-encryption key per profile or capsule version.
- Wrap that data key for the intended reader authorization domain using a vetted key-wrapping design.
- Include a format version, key identifier, nonce, ciphertext plus authentication tag, issue time, and expiry / freshness metadata.
- Authenticate issuer and metadata as appropriate; encryption alone does not prove who created the capsule.

This is a design direction, not a completed cryptographic implementation. Do not write custom cryptography.

## Reader credential model

Offline access requires a reader credential that was provisioned securely before disconnection. The credential should be scoped to an authorized organization or role, stored using the platform's secure facilities where available, and have a defined validity window.

Avoid a universal shared decryption key. A single shared key creates a large blast radius if one reader or workstation is compromised. The final key-wrapping and reader-enrollment scheme requires expert security review.

## Freshness and revocation

Offline readers cannot immediately receive a cardholder's latest update, a withdrawn consent setting, or a new revocation. Therefore:

- Every capsule has an issue time and last-confirmed time.
- Readers display stale or expired status prominently.
- Reader credentials have bounded offline validity.
- Reconnection triggers policy, revocation, and update synchronization.
- A lost card can be suspended online, but a disconnected reader may not know until it reconnects.
- The product must communicate this limitation honestly; offline revocation is not instantaneous.

## Storage constraints

NFC tag memory varies by tag model and usable NDEF capacity. The encrypted capsule, metadata, key wraps, and signatures may exceed a small tag's capacity. Select the tag only after measuring the encoded envelope size and testing real phones/readers. Keep the emergency summary small; do not solve capacity by removing essential security controls.

## Degraded-mode behavior

- Invalid authentication tag: do not display decrypted data; show a clear error.
- Unsupported version: do not guess the format; request an approved app update or online refresh.
- Expired capsule: show a prominent warning and follow the defined emergency policy; do not silently treat it as current.
- Reader credential expired: deny access or follow the explicitly approved fallback policy; never bypass authorization ad hoc.
- No audit storage: show that access could not be recorded and follow the policy defined by the deployment authority.
- Duplicate or cloned card data: detect where possible, but do not assume NFC UID alone prevents copying.

## Required design decisions

- Who is permitted to read the offline capsule?
- Who provisions reader credentials?
- What is the maximum offline credential lifetime?
- How are credentials revoked and devices reported lost?
- What is the policy for stale or expired emergency information?
- Which exact NFC tag and phone models are supported?
- How is card replacement handled?
