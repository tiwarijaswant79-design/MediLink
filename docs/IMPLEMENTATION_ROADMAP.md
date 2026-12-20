# Implementation Roadmap

This roadmap separates the concept from features that must be implemented and tested.

## Phase 1 — Product and data foundation
- [x] Define the project positioning and intended user flow.
- [x] Draft the emergency-summary data schema.
- [x] Create synthetic example data.
- [x] Add a local structural validator and unit tests.
- [ ] Review the field list with healthcare and privacy stakeholders.
- [ ] Confirm cardholder, responder, and issuer roles.

## Phase 2 — NFC proof of concept
- [ ] Select NFC tag based on measured payload size and phone compatibility.
- [ ] Implement NDEF reading and writing with versioned envelope support.
- [ ] Test malformed, truncated, and oversized payloads.
- [ ] Demonstrate card read/write using synthetic data only.

## Phase 3 — Secure offline capsule
- [ ] Select vetted cryptographic libraries and design.
- [ ] Define key hierarchy, wrapping, provisioning, rotation, and revocation.
- [ ] Implement authenticated encryption and issuer authenticity checks.
- [ ] Provision an authorized test reader.
- [ ] Demonstrate decryption in airplane mode.
- [ ] Perform independent security review.

## Phase 4 — Reader application
- [ ] Build card scanning and format validation.
- [ ] Add local credential checks and secure storage.
- [ ] Display data provenance and freshness warnings.
- [ ] Add local audit logging.
- [ ] Add accessible emergency-view UI.

## Phase 5 — Online profile and synchronization
- [ ] Build cardholder profile management.
- [ ] Add secure capsule refresh and card replacement.
- [ ] Add audit synchronization and conflict handling.
- [ ] Add revocation and lost-device workflows.

## Phase 6 — Controlled pilot readiness
- [ ] Complete privacy impact and threat reviews.
- [ ] Test with synthetic and consented test data.
- [ ] Complete independent security assessment.
- [ ] Obtain required institutional, clinical, and legal approvals.
- [ ] Train users and define support / incident processes.
- [ ] Run a limited, supervised evaluation before any wider deployment.
