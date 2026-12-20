# Privacy and Consent

## Data minimization

Only include information with a clear emergency purpose in the offline capsule. A physical card should not carry an entire medical history or unrelated identity data.

## Consent model

The cardholder should be able to:
- Understand what fields are stored in the emergency capsule.
- Choose which optional fields are included, subject to the service's safety policy.
- Review and correct their profile.
- See when the capsule was last updated.
- Request suspension, replacement, or deletion through a documented process.
- Understand the limits of offline revocation and stale-data handling.

Emergency access and any legally permitted exceptions must be defined with qualified healthcare, legal, and privacy stakeholders before deployment. Do not invent a blanket consent exception.

## Provenance and correction

Every clinically relevant value should carry a source and last-updated time. Patient-reported, clinician-verified, and imported values must remain distinguishable. Corrections should create an auditable change rather than silently rewriting the history.

## Access and retention

- Limit reader access to authorized roles and purposes.
- Show only the minimum necessary information for the use case.
- Keep an access log with minimal data.
- Protect local logs while offline and synchronize securely when online.
- Define retention and deletion periods.
- Never use real patient data in sample files, public issues, screenshots, or demos without a lawful basis and appropriate approvals.

## Children and dependent users

A deployment involving children or people who cannot independently manage consent requires additional guardian, safeguarding, and legal review. Do not assume the adult cardholder workflow applies.

## Legal review

Before any real deployment, obtain current advice on applicable data-protection, health-record, clinical, consumer, and cybersecurity requirements in each operating jurisdiction. This document is an engineering checklist, not legal advice or a compliance claim.
