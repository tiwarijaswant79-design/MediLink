# MediLink
### Offline-First NFC Medical Identity & Emergency Information System

**A patient-centred emergency information layer designed to make a concise, trusted medical summary available when time or internet connectivity is limited.**

MediLink explores how an NFC-enabled card and a companion reader application can help an authorized responder access a **small, encrypted emergency medical summary offline**, while supporting a richer profile, user-controlled updates, and synchronization when connectivity returns.

> **Project status:** This repository is a product and engineering blueprint with a working data-format validator. It is not a claim that a production-ready NFC card, mobile application, cryptographic key service, healthcare integration, or clinical workflow has already been deployed. Hardware, app framework, encryption implementation, and partner integrations must be added and validated against the actual build.

---

## The idea

In an emergency, a person may be unable to communicate important information. A hospital or responder may need to know a small number of details quickly: a serious allergy, a critical medication, a relevant medical condition, an emergency contact, or where to find verified information.

MediLink is designed around a simple interaction:

1. A person carries a MediLink NFC card.
2. An authorized reader app taps the card.
3. The app reads an encrypted emergency-information capsule stored on the card.
4. An eligible offline reader can decrypt the capsule using credentials provisioned before losing connectivity.
5. The app clearly displays the information's source and last-confirmed time.
6. Access is recorded locally and synchronized when a trusted connection becomes available.

The goal is not to put an entire medical record on a card. The goal is to make a **minimal, carefully governed emergency summary** accessible under constrained conditions.

## At a glance

| Field | Details |
|---|---|
| Project | MediLink |
| Full description | Offline-First NFC Medical Identity & Emergency Information System |
| Domain | Digital health, NFC, privacy engineering, mobile applications, emergency workflows |
| Project lead / repository maintainer | Jaswant Prakash Tiwari |
| Academic background | B.Tech Computer Science & Engineering, Dr. C. V. Raman University, Chhattisgarh |
| Core differentiator | Offline access to a limited encrypted emergency medical summary |
| Primary interaction | NFC tap using an authorized reader application |
| Online mode | Optional richer profile, updates, and synchronization |
| Offline mode | Encrypted emergency capsule plus pre-provisioned authorized reader credentials |
| Implementation status | Blueprint, schemas, sample data, and validator included; app and hardware implementation to be added |

## The problem

Emergency medical information is often fragmented across paper records, phone apps, hospital systems, and identity services. A digital service that depends entirely on network access may be unavailable precisely when connectivity is poor. Conversely, putting sensitive health information in plain text on a physical card creates serious privacy risks if the card is lost, copied, or scanned by an unauthorized person.

MediLink investigates the middle ground: an offline-capable, encrypted, minimal emergency summary with explicit data provenance, freshness indicators, access controls, and a path to online synchronization.

## What makes MediLink different

MediLink is not intended to be another generic NFC link or a replacement for a health ID, insurance card, hospital record system, or government health programme.

Its design focus is the combination of:

- **Offline-first emergency access:** a limited summary can be made available without a live internet connection, subject to a pre-authorized reader and valid local credentials.
- **Encryption at rest on the card:** the NFC payload should contain ciphertext, not readable medical details.
- **Minimal disclosure:** only emergency-relevant fields belong in the offline capsule; a complete medical history should not be copied onto the card.
- **Data provenance:** each important value should identify whether it is patient-reported, clinician-verified, or imported from a trusted source.
- **Freshness visibility:** the reader shows when the information was last confirmed and warns when the offline copy may be stale.
- **Controlled emergency access:** offline access is limited to provisioned readers, with local audit events that can synchronize later.
- **Online/offline continuity:** online services may update the profile and prepare a new encrypted capsule, while the physical card remains useful in a connectivity gap.

### Relationship to existing health identity systems

MediLink should be positioned as a complementary emergency-information tool, not as a replacement for ABHA, Ayushman Bharat, insurance products, hospital systems, or any public health programme. This repository does not claim official affiliation, certification, government endorsement, or live integration with those systems. Any future interoperability must use authorized interfaces, applicable standards, and appropriate consent.

## System overview

```mermaid
flowchart TD
    A[Patient / Card Holder] --> B[MediLink NFC Card]
    B -->|Encrypted emergency capsule| C[Authorized Reader App]
    C --> D{Connectivity available?}
    D -->|No| E[Offline credential check]
    E --> F[Decrypt limited emergency summary]
    D -->|Yes| G[Authenticate and check current profile]
    G --> H[Retrieve authorized profile data]
    F --> I[Source + freshness + warning display]
    H --> I
    I --> J[Human review by responder]
    J --> K[Local access audit]
    K -->|When online| L[Secure audit synchronization]
```

This is a logical architecture. The cryptographic key service, reader enrollment, storage, and mobile app remain implementation work unless separately demonstrated.

## Offline mode: the central design decision

The offline mode is a real feature target, not simply a card that opens a website. The card is intended to carry a compact encrypted emergency capsule. An authorized reader must have the necessary credentials provisioned in advance so it can access the capsule without contacting a server.

This creates engineering responsibilities that must be solved carefully:

1. **Key provisioning:** readers receive scoped credentials before going offline.
2. **No universal master key:** compromise of one reader should not expose every card or profile.
3. **Credential expiry and revocation:** offline readers cannot learn about a new revocation until they reconnect, so credential lifetimes and risk must be explicit.
4. **Freshness:** the app displays the capsule's issue and last-confirmed times; stale data must never look current.
5. **Audit:** offline access events are stored securely on the reader and synchronized later.
6. **Card loss:** the user or issuing organization needs a process to suspend or replace a card and rotate relevant credentials.

Read [`docs/OFFLINE_FIRST_DESIGN.md`](docs/OFFLINE_FIRST_DESIGN.md) and [`docs/SECURITY_THREAT_MODEL.md`](docs/SECURITY_THREAT_MODEL.md) before implementing this feature.

## What information belongs in the emergency capsule?

The offline capsule should be deliberately small. Candidate fields, subject to user choice and clinical / privacy review, include:

- Display name or a minimal identity reference
- A small set of emergency-relevant conditions
- Severe allergy information
- Critical medication information
- Blood group only when the source and verification state are visible, and never as a substitute for clinical testing
- Emergency contact instructions
- Last-confirmed timestamp and data provenance

Do not place a full medical record, identity document number, insurance credentials, passwords, or unrelated personal details on the card. The exact field list must be finalized with users and qualified healthcare stakeholders.

## Data trust and provenance

A value is not automatically medically verified because it appears in an app. MediLink distinguishes:

- `patient_reported` — entered or confirmed by the card holder.
- `clinician_verified` — verified by an appropriately authorized healthcare professional or source.
- `trusted_import` — received from an approved connected source, with provenance retained.
- `unknown` — source or verification is not established.

The app must display provenance and timestamps near high-impact information. It must not silently upgrade patient-reported data to clinician-verified data.

## Project modules

| Module | Responsibility | Repository status |
|---|---|---|
| NFC card format | Carry a compact encrypted capsule | Format design documented; hardware to confirm |
| Emergency summary schema | Define minimal, structured data | JSON Schema included |
| Reader application | NFC read, authorization, display, audit | Blueprint only; app source not supplied |
| Offline credential model | Allow authorized offline access | Design requirements documented; implementation pending |
| Online profile service | Profile updates and synchronization | Blueprint only |
| Audit and sync | Record access and reconcile when online | Design requirements documented |
| Data validator | Check example profile structure | Python utility and tests included |

## Repository structure

```text
MediLink_GitHub_Repository/
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── PRIVACY.md
├── LICENSE-NOTICE.md
├── GITHUB_UPLOAD_GUIDE.txt
├── PUBLISHING_CHECKLIST.txt
├── pyproject.toml
├── docs/
│   ├── PRODUCT_VISION.md
│   ├── SYSTEM_ARCHITECTURE.md
│   ├── OFFLINE_FIRST_DESIGN.md
│   ├── NFC_CARD_FORMAT.md
│   ├── SECURITY_THREAT_MODEL.md
│   ├── PRIVACY_AND_CONSENT.md
│   ├── EMERGENCY_WORKFLOW.md
│   ├── DIFFERENTIATION_AND_INTEROPERABILITY.md
│   ├── IMPLEMENTATION_ROADMAP.md
│   ├── VALIDATION_AND_TEST_PLAN.md
│   ├── DEMO_AND_PITCH.md
│   └── PROJECT_LEAD_PROFILE.md
├── schemas/
│   ├── emergency-summary.schema.json
│   └── encrypted-capsule-envelope.schema.json
├── examples/
│   └── synthetic-emergency-summary.json
├── tools/
│   └── validate_summary.py
├── tests/
│   └── test_validate_summary.py
├── assets/
│   └── README.md
└── .github/
    ├── ISSUE_TEMPLATE/
    └── workflows/
```

## Run the included validator

The repository includes a small standard-library Python utility to check the structure of a decrypted emergency-summary JSON object. It is a data-format check only: it does not encrypt, decrypt, authenticate, or certify medical information.

```bash
python tools/validate_summary.py examples/synthetic-emergency-summary.json
python -m unittest discover -s tests -v
```

## Safety, privacy, and limitations

- MediLink is an information-access prototype, not a diagnostic system or medical device claim.
- It does not replace medical judgment, emergency services, hospital records, or clinical verification.
- NFC proximity is not proof of identity or authorization.
- Encryption is only one part of security; key provisioning, revocation, device security, app authorization, and audit controls are equally important.
- An offline record can be stale or incomplete. The reader must display timestamps and warnings.
- Offline revocation cannot be immediate for a device that has not reconnected.
- Emergency access must follow a defined legal, ethical, consent, and governance model.
- Never test with real patient data in a public repository.

## About the project lead

**Jaswant Prakash Tiwari** is a B.Tech Computer Science & Engineering student at Dr. C. V. Raman University, Chhattisgarh, interested in building practical technology across software, AI, IoT, embedded systems, and public-impact applications.

MediLink brings together several of those interests: a physical NFC interaction, an offline-first software architecture, privacy and security engineering, structured data, and a real-world emergency-use problem. The emphasis is on engineering a system that is useful under difficult conditions without treating sensitive medical information casually.

See [`docs/PROJECT_LEAD_PROFILE.md`](docs/PROJECT_LEAD_PROFILE.md) for a concise portfolio biography and project pitch.

## Intellectual property and reuse

This starter uses a conservative copyright notice rather than assuming that the project is open source. Confirm ownership, contributor permissions, and any applicable institutional or competition terms before publishing implementation files. See [`LICENSE-NOTICE.md`](LICENSE-NOTICE.md).

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). Contributions should document security assumptions, data provenance, accessibility, and reproducible tests.

---

**MediLink — the right emergency information, available when connectivity isn't.**

Updates on 22nd DEC
