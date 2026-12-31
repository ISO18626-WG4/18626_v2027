# ISO 18626:2027 — Consolidated schema candidate

**Working draft for committee review — 30 December 2026**

This XSD combines the cumulative error-handling candidate and implementer-profile candidate. It preserves the earlier request-conversion baseline (extensions, conditionals, financials, multi-volume, lost/damaged/replacement, optional statusInfo, electronic loans, shipping/tracking/addressing, broker scope, human communication, message correlation, Undo/corrected delivery, transfer and conversion/retry). All declarations from the error-handling candidate other than the envelope, and all new declarations from the implementer-profile candidate, are unchanged. The envelope gains the two previously proposed profile messages and one proposed shared profile confirmation; no original transaction message types or lifecycle values are removed.

## Integration decision requiring review: profile confirmation

The earlier profile draft defined a request and substantive response but deferred reconciliation with the general confirmation/error contract. The combined schema proposes a third profile-specific message, implementerProfileConfirmation, for acknowledgment of either profile message. Reusing this single type avoids two nearly identical confirmation types, avoids treating a profile request as an ILL Request, and maintains the distinction between successful processing and a substantive result. The proposed confirmation supports the same messageStatus, repeatable errorData and extensions as transaction confirmations. It uses a profile-specific confirmationHeader, retaining the profile requester and subject orientation and applicable network identifiers where safely established. The timestamp, timestampReceived, messageStatus, messageId and inReplyTo are mandatory; no ILL request identifier is required or permitted.

Proposed normative reconciliation (not a claim of prior committee approval):

- Both implementerProfileRequest and implementerProfileResponse SHALL be subject to the general immediate confirmation contract, using implementerProfileConfirmation. A confirmation SHALL NOT itself receive a confirmation.
- The confirmation's inReplyTo SHALL identify the original profile message being confirmed, not a transaction identifier or the original profile request when the message being confirmed is its substantive response.
- The three messageStatus values and the diagnostic aggregation rules SHALL apply identically to profile and transaction confirmations. A profile confirmation SHALL NOT establish the existence, absence, validity or scope of a profile beyond the specific processing result being reported.
- Profile availability SHALL remain a substantive implementerProfileResponse result. A well-formed profileUnavailable response MAY be processed successfully and confirmed OK. An ERROR confirmation SHALL NOT be used merely because a requested applicable profile is unavailable.
- The confirmed message's requestingAgencyId, supplyingAgencyId and applicable network orientation SHALL be retained when reliably established and when disclosure is authorized. The trusted issuer SHALL NOT fabricate missing identifiers; a malformed or unauthorized exchange remains subject to the security and correlation rules.
- An optional profileRef SHALL identify the applicable profileId and profileVersion in the established agency/network context; no profile lookup is required to process a valid diagnostic. A diagnostic profileRef SHALL NOT imply that the profile or its data has been accepted or retrieved.
- No transaction statuses, replay schedules, profile refresh schedules, transport authentication mechanisms or new routing obligations are created by the profile confirmation. No diagnostic-only mustUnderstand extension SHALL prevent processing an otherwise valid core confirmation.

This is an integration proposal, not an independently approved change. The earlier implementerProfile.md and errorHandling.md drafts continue to describe their respective checkpoints; this note supplies the reconciliation text pending normative consolidation.

## Separate documents and open codes

Authentication and authorization remain governed by the separate normative proposal and existing security/transport arrangements; the profile advertises capabilities and public credential discovery. Its metadata does not establish trust or authorization. The open-code registry and generated registry/value XSDs remain independently maintainable; the core XSD does not import a closed enumeration of open codes. The candidate error registry still requires CILLT and committee review. InvalidExtension remains a proposed closed error classification.

The profile candidate's optional ttl and messageReplayRetentionPeriod declarations remain in place; the earlier profile prose still requires alignment with the TTL decision. Candidate detailed profile fields (community references, federation metadata, request requirements and deflections) remain subject to the previously documented review. No implementation policy or normative document is silently changed.

## Verification and limitations

The combined core XSD compiles in XSD 1.0 using libxml2/lxml. All 196 XML envelopes in the cumulative request-conversion chain document, 12 existing profile envelopes and 11 error-handling envelopes validate unchanged. Six additional profile-confirmation examples validate. Structural and illustrative application tests exercise mandatory correlation, lack of transaction IDs in profile confirmations, diagnostic completeness, outcomes and no acknowledgement loops. The independent error registry validates against its own registry XSD; all 29 proposed open error codes map to the 18 closed classifications.

This is a structural candidate, not a ratified standard or tested live deployment. Conditional requirements (including inReplyTo where diagnostic-bearing agency messages occur), highest-severity aggregation, QPath, profile completeness, trust/authorization and scope remain normative application constraints. The older broker message chains, earlier functional snapshots, normative markdown and core reference documents still need final consolidated migration and review. No changes to GitHub have been made.

The two previous candidate XSDs remain intact, so the committee can still examine their separate amendments if desired.
