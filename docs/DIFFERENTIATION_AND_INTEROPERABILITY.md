# Differentiation and Interoperability

## Product positioning

MediLink focuses on **offline access to a minimal encrypted emergency medical summary** through an NFC card and an authorized reader app.

It should not be described as a replacement for:
- A hospital electronic medical record
- A national or regional health identity system
- A public health-benefit or insurance card
- A clinical diagnosis or treatment system

The differentiating design question is not simply “Can a phone read an NFC card?” It is: **Can an authorized reader retrieve a minimal, encrypted, provenance-aware emergency summary when no network is available, while preserving meaningful privacy and security controls?**

## Comparison dimensions

| Dimension | Generic NFC contact card | Online-only medical profile | MediLink target design |
|---|---|---|---|
| NFC tap interaction | Often | Optional | Yes |
| Requires internet at point of access | Depends on link | Usually | No, for provisioned offline readers |
| Medical data on physical token | May be plaintext/link | Usually server-side | Encrypted minimal capsule |
| Reader authorization | Often absent | Account / server auth | Pre-provisioned scoped offline credentials |
| Data provenance | Often unclear | Depends on source | Explicit field-level provenance target |
| Freshness warning | Rare | Can be live | Required for offline copy |
| Offline audit | Usually absent | Server-side | Local audit with later sync target |

This is a positioning framework, not a market survey or a claim that competing products lack these capabilities.

## Interoperability principles

- Do not claim ABHA, ABDM, hospital, insurer, or government-system integration unless a working, authorized integration exists.
- Use approved standards and interfaces where applicable.
- Obtain consent and authorization before importing or sharing health records.
- Preserve provenance and source identifiers when importing data.
- Do not scrape private portals or bypass access controls.
- Keep the offline capsule independent of any one online provider where practical.

## Future interoperability work

1. Identify the target ecosystem and approved technical standards.
2. Confirm available APIs, credentials, and legal basis.
3. Map fields without silently changing meaning or verification status.
4. Test consent, correction, and revocation flows.
5. Keep a clear fallback when external services are unavailable.
