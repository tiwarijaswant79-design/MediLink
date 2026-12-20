# Emergency Workflow

This is a product workflow proposal, not clinical guidance.

## Cardholder setup

1. The cardholder creates or enrolls a MediLink profile through the approved process.
2. The app explains the exact emergency fields and how offline access works.
3. The cardholder supplies or confirms selected information.
4. Verification status is recorded for each field.
5. The service generates a compact encrypted capsule.
6. The capsule is written to and read back from the selected NFC card.
7. The cardholder receives instructions for updating, replacing, or suspending the card.

## Reader preparation

1. An authorized organization enrolls a reader device.
2. Scoped credentials and policy material are provisioned securely.
3. The app records credential expiry and last synchronization time.
4. The device is tested in airplane mode using synthetic profiles.

## Emergency access

1. The responder opens the approved MediLink reader app.
2. The card is tapped to the reader.
3. The app validates the envelope and local reader authorization.
4. If authorized, the app decrypts the minimal summary offline.
5. The interface shows provenance, last-confirmed time, and any stale-data warning.
6. The responder makes an independent assessment; MediLink does not recommend treatment.
7. The app records a local access event.
8. When online, the event is synchronized according to policy.

## Failure paths

- Invalid or tampered payload: do not display data.
- Reader not authorized: explain that access is unavailable and follow the organization's approved fallback process.
- Expired or stale capsule: display a prominent warning; do not imply data is current.
- Unsupported card or app version: provide a safe upgrade / support path.
- No network: continue only if the reader's offline authorization is valid.
- No ability to log access: follow the explicitly approved policy; do not silently skip audit controls.

## Clinical boundary

MediLink presents information. It does not verify the patient's current condition, interpret test results, recommend medication, or replace clinical judgment.
