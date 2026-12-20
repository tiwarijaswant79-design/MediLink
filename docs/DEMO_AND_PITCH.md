# MediLink — Demo and Pitch Notes

## 30-second introduction

“MediLink is an offline-first NFC medical identity and emergency information system. In an emergency, a person may not be able to explain important medical information, and internet access may not be available. MediLink is designed to let an authorized reader access a small, encrypted emergency medical summary directly from an NFC card, even offline, using credentials provisioned in advance. The app makes the source and last-confirmed time visible, records access locally, and synchronizes when connectivity returns. The focus is not just NFC; it is privacy-aware emergency access when connectivity is unreliable.”

## 2-minute project explanation

“Most digital medical profiles assume that a phone or hospital system can reach a server. That assumption may fail in a connectivity gap. A plain-text medical card creates the opposite problem: sensitive data can be exposed if the card is lost or copied.

MediLink explores a middle path. The card carries a compact encrypted emergency capsule, not a complete medical history. An authorized reader that has been securely provisioned beforehand can decrypt the permitted summary without a live network connection. The app distinguishes patient-reported information from clinician-verified information, shows when the capsule was last confirmed, and records an access event for later synchronization.

Our key engineering challenges are offline key provisioning, revocation delay, NFC capacity, data freshness, consent, and secure reader devices. We are treating these as core parts of the design rather than adding encryption as a last-minute feature. MediLink is intended to complement existing healthcare systems, not replace them or claim official integration.”

## Demo sequence using synthetic data

1. Show the synthetic emergency summary used for the test.
2. Show the card's versioned encrypted payload; do not display plaintext medical data on the tag.
3. Put the authorized test reader in airplane mode.
4. Tap the card and show the offline authorization and read flow.
5. Show the summary with provenance and last-confirmed time.
6. Show an unauthorized / expired reader failure case.
7. Show the local audit event and explain how it syncs when online.

Do not claim the demo works until the complete flow has been implemented and tested. Use synthetic data for public demonstrations.

## Strong closing line

“MediLink is built around one simple principle: critical emergency information should not become inaccessible just because the internet does.”
