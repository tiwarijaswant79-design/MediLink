# Validation and Test Plan

## Data-format tests
- Valid synthetic summary passes schema validation.
- Missing required field is rejected.
- Unknown field is rejected or explicitly handled by a versioned extension policy.
- Invalid timestamp is rejected.
- Oversized fields and lists are bounded.
- Unsupported schema version fails safely.

## NFC tests
- Read/write on each supported tag and phone model.
- Measure the full serialized payload size.
- Confirm interrupted writes do not leave a payload falsely marked as valid.
- Test malformed NDEF records, truncation, replay, and duplicate cards.
- Test card loss and replacement process.

## Security tests
- Unauthorized reader cannot decrypt.
- Tampered ciphertext fails authentication.
- Wrong, expired, or revoked credentials follow the defined policy.
- No universal secret is embedded in the app or source repository.
- Keys are held in platform-approved secure storage where possible.
- Local audit events resist casual modification and sync safely.
- Offline revocation delay and credential expiry are explicitly tested.

## Offline tests
- Put the reader in airplane mode before tapping.
- Confirm valid pre-provisioned reader can access an eligible synthetic capsule.
- Confirm no live server lookup is needed for the approved offline path.
- Confirm last-confirmed and expiry warnings remain visible.
- Confirm audit event is stored locally and later synchronized.
- Confirm expired reader credentials do not silently bypass policy.

## Usability and accessibility
- Test one-handed NFC scanning and clear feedback.
- Make emergency information readable and avoid dense screens.
- Ensure source and stale-data notices are visible, not hidden in settings.
- Test accessibility text size, contrast, and screen-reader labels.
- Avoid displaying more information than the reader's role needs.

## Clinical and operational evaluation
- Have qualified stakeholders review the emergency field set and terminology.
- Verify that patient-reported values are not represented as clinician-verified.
- Test correction and card replacement workflows.
- Confirm the interface does not provide diagnostic or treatment recommendations.

## Release gates
No real patient data or operational pilot should be used until the data model, consent, key-management, privacy, security, clinical workflow, and applicable legal requirements have been reviewed and approved.
