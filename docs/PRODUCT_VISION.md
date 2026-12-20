# Product Vision

## One-line vision

MediLink is an offline-first NFC medical identity and emergency-information system that gives authorized responders access to a minimal, encrypted medical summary when connectivity is unavailable.

## User problem

A person in an emergency may be unconscious, distressed, unable to communicate, or separated from their phone and documents. Relevant information can be difficult to retrieve quickly. Systems that require a live server may fail in low-connectivity conditions, while unencrypted physical cards expose sensitive information if lost or copied.

## Product promise

A deliberate NFC interaction should provide an authorized responder with a concise, readable, provenance-aware emergency summary, even when the internet is unavailable—without exposing the full medical record on the card.

## Primary users

- Card holder / patient: chooses and maintains the emergency information they want to make available.
- Emergency responder: uses an authorized reader to access information for an appropriate emergency purpose.
- Healthcare professional: may verify selected information and help maintain accuracy.
- Issuing organization: provisions cards and reader credentials under a documented governance process.

## Product principles

1. Offline-first, not offline-only.
2. Data minimization by design.
3. Encrypted card payload; no readable health details in an ordinary NDEF record.
4. Patient choice, understandable consent, and revocation processes.
5. Clear distinction between patient-reported and verified facts.
6. Visible freshness and uncertainty.
7. Human judgment remains primary.
8. Interoperability only through authorized standards and interfaces.

## Non-goals

- Replacing an electronic health record.
- Replacing ABHA, Ayushman Bharat, insurance cards, or government services.
- Diagnosing, prescribing, or recommending treatment.
- Automatically dispatching an ambulance or contacting emergency services.
- Claiming that an NFC tap proves the card holder's identity.
- Putting a person's complete medical history on a physical card.
