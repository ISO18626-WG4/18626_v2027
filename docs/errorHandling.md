# Error handling

**ISO 18626:2027 — Working draft, 30 December 2026**

**Status:** Proposed normative text for committee review. Read with authenticationAndAuthorization.md, extensionErrorHandling.md, broker.md, undo.md and implementerProfile.md. This amendment is cumulative from the request-conversion candidate; implementer profile messages are not yet incorporated into the core XSD.

## 1 Scope

This section specifies message confirmation, correlation and structured diagnostic reporting. It distinguishes transport and security failures, unsuccessful protocol processing, uncertainty about processing, and ordinary business outcomes.

A protocol error SHALL NOT independently establish a fulfillment, financial, supplier review or replacement status. No generic Error transaction status is introduced. Unfilled, rejected renewal, expired conditions, AgedOut and similar outcomes SHALL retain their established business semantics. A successful confirmation SHALL NOT signify that a loan, copy, renewal, cancellation, negotiation, transfer or other business outcome has been completed.

## 2 Authentication and authorization

Authentication and authorization SHALL precede protocol processing. A message from an unauthenticated, untrusted or unauthorized source SHALL NOT be processed as an authorized business operation. The applicable transport and authentication mechanisms SHALL communicate security failures at their appropriate boundary.

Where the source has been authenticated and verified as trusted, and disclosure of the diagnostic is authorized, an application MAY communicate a correlated AuthorizationFailure diagnostic for a disallowed operation or scope. It SHALL NOT disclose protected transaction, agency, credential or patron information. A transport authentication failure SHALL NOT be converted into a successful ISO acknowledgement.

Where reliable identification of the original message is impossible, no messageId or inReplyTo SHALL be fabricated. Applicable transport failure handling SHALL be used. Authentication errors do not require a valid ISO confirmation where the security boundary precludes one.

## 3 Confirmation contract

Each protocol exchange has its own confirmation. Confirmation of receipt and acceptance for protocol processing is distinct from delivery of a later substantive business response. The three confirmation message types SHALL use the same contract.

| Observed outcome | Transmitted messageStatus | errorData | Meaning |
|---|---|---|---|
| OK | OK | SHALL NOT be present | The operation was successfully processed at the protocol level. |
| WARNING | WARNING | Mandatory, repeatable; all severities WARNING | Protocol processing succeeded; one or more non-blocking problems were reported. |
| ERROR | ERROR | Mandatory, repeatable; at least one severity ERROR | The requested protocol operation was not applied. Non-blocking diagnostics MAY also be reported. |
| Indeterminate | No valid correlated confirmation | Not applicable | The receiving application's outcome cannot be established from the available confirmation. |

A confirmation's messageStatus SHALL reflect the highest severity of its reported diagnostics. WARNING SHALL NOT be used where the requested protocol operation was not applied; ERROR SHALL NOT be used where it was successfully applied. An application SHALL NOT report successful or unsuccessful processing as a known outcome while that outcome is uncertain.

Acceptance of a Request, Renew, Cancel or similar operation for processing SHALL NOT constitute the substantive result of that operation. The appropriate response SHALL communicate that result under the applicable functional rules. The absence of a business response SHALL NOT be interpreted as a refusal, approval or change in authoritative status.

A confirmation SHALL NOT be acknowledged by a second confirmation. A receiver SHALL NOT generate an error confirmation in response to an error confirmation. An invalid, absent or uncorrelatable confirmation SHALL leave the original exchange indeterminate. A valid confirmation received later MAY resolve that uncertainty. No INDETERMINATE messageStatus or severity is introduced.

## 4 Message identity, correlation and replay

| Element | Occurrence | Semantics |
|---|---|---|
| messageId | Mandatory | Opaque identifier assigned by the message issuer, unique in its applicable issuing context. |
| inReplyTo | Mandatory for confirmation and diagnostic-bearing messages; otherwise as required by the applicable functional rules | Identifier of the message to which the response or diagnostic relates in that protocol exchange. |

Message identifiers SHALL NOT be assumed to encode state, sequence or request identifiers. An implementation MAY use a UUID, a locally assigned sequence or another unique value within its issuing context.

All messages containing structured errorData SHALL include inReplyTo in their header or confirmationHeader. The identifier SHALL refer to an identifiable message in the corresponding exchange with the recipient. All diagnostic entries in one message SHALL relate to that referenced message; distinct referenced messages require distinct diagnostic-bearing messages. An implementation SHALL NOT fabricate a correlation identifier where the original identity cannot be reliably established.

A retransmission of an unchanged message SHALL retain its original messageId and original message content. A materially revised message SHALL have a new messageId. A receiving application SHALL NOT apply the effects of a previously processed message more than once when that message is recognised as a duplicate. A recognised identical retransmission MAY receive the established confirmation again; it SHALL NOT restart an established review interval. Reuse of the same messageId in the same authenticated issuing context for different content SHALL NOT cause the new operation to be applied and SHALL be reported as MessageIdentifierConflict where safe and correlatable.

The scheduling, initiation, tracking, retention, frequency, escalation and implementation of replay are outside the scope of this standard. Message identifiers, message history and applicable previous-state information enable an implementation to reconcile uncertain processing. No replay request or replay status is introduced. An elapsed retention interval or absence of a known duplicate SHALL NOT establish that an earlier operation did not occur.

An implementer profile MAY advertise the period for which duplicate recognition is supported. This is a capability declaration, not a replay instruction. No protocol-wide retry interval or automatic replay requirement is introduced.

## 5 Structured diagnostics

errorData SHALL be repeatable within confirmations and MAY be repeated within correlated agency messages where diagnostics are relevant to a Notification or an applicable substantive response. A diagnostic in an agency message SHALL NOT substitute for the authoritative fulfillment status. Each such agency message is itself subject to normal immediate confirmation processing; its diagnostic severity is not the result of processing that new message.

| Element | Occurrence | Semantics |
|---|---|---|
| severity | Mandatory | WARNING or ERROR, reflecting the individual problem, not a transaction status. |
| errorType | Mandatory | Closed classification. |
| errorCode | Mandatory | Specific open code consistent with errorType; existing scheme attribute conventions apply. |
| supplyingAgencyId | Optional | Supplying institution or network to which the diagnostic pertains. |
| supplyingNetworkId | Optional | Applicable network context of the diagnostic attribution. |
| errorPath | Conditionally mandatory | Namespace-qualified path (QPath) to an affected element, attribute or expected element where meaningful and safe. |
| errorValue | Optional, nillable | A problematic value or explicit null, if safe to disclose. |
| helpText | Mandatory | Nonblank human-readable explanation suitable for troubleshooting. |
| profileRef | Optional | Applicable profile identity/version; see Section 8. |
| extensions | Optional | Supplemental diagnostic information; see extensionErrorHandling.md. |

The errorCode SHALL identify the specific circumstance. An unrecognised open code SHALL NOT invalidate an otherwise valid diagnostic; the receiving application SHALL retain the closed classification and severity. Help text SHALL explain the circumstance without being required to establish machine-readable meaning. An additional errorDetail field is not introduced.

An implementation SHALL NOT echo credentials, access tokens, unauthorized patron data or other protected information in diagnostics. An omitted errorValue conveys no assertion about the value. An empty element means an empty string; xsi:nil="true" represents an explicit null, including an expected but absent value. The literal string "null" is not equivalent to explicit null. A withheld value SHALL NOT be represented as null merely because disclosure is prohibited.

### 5.1 QPath

QPath identifies a location in the original message, not the message carrying the diagnostic. A QPath SHALL begin with a slash followed by the qualified payload root (request, supplyingAgencyMessage or requestingAgencyMessage, or the applicable profile message when adopted). The envelope is excluded. Element steps are separated by slashes and SHALL contain namespace-qualified names. The prefix SHALL be bound to the corresponding namespace URI in the diagnostic message. Prefix spelling in the original message is immaterial.

A step MAY contain a one-based occurrence index in square brackets, counting siblings with the same expanded name in document order; it SHALL include an index wherever necessary to identify a particular occurrence. An attribute step begins with @ and is the final step; an unqualified attribute name denotes a no-namespace attribute. A path MAY point to an expected but absent element or attribute. QPath SHALL NOT be interpreted as executable XPath; functions, wildcards, predicates other than occurrence indices, and traversal operators are prohibited.

Examples:

- `/ill:request/ill:serviceInfo/ill:serviceType`
- `/ill:request/ill:extensions/ill:extension[2]/ill:extensionVersion`
- `/ill:request/ill:requestingAgencyInfo/ill:requestingAgencyCode/ill:agencyIdType/@ill:scheme`

A message-wide failure or a downstream failure without a meaningful path in the corresponding original message MAY omit errorPath. A broker SHALL NOT present an internal downstream path as if it identified a location in the recipient's original message.

### 5.2 Closed error classifications

The following candidate list retains the five legacy classifications and adds twelve general classifications and one extension classification. The precise mappings and additional codes remain subject to committee review.

| errorType | Meaning | Illustrative open errorCode |
|---|---|---|
| UnsupportedActionType | A recognised message carries an unsupported action. | UnsupportedAction |
| UnsupportedReasonForMessageType | A reason for message is unsupported. | UnsupportedReasonForMessage |
| UnrecognisedDataElement | An element is not recognised in this context. | UnknownDataElement |
| UnrecognisedDataValue | A value is unrecognised. | UnknownDataValue |
| BadlyFormedMessage | Core message syntax or structure is invalid. | InvalidMessageStructure |
| UnsupportedMessageType | The message type is not supported. | UnsupportedMessage |
| UnsupportedProtocolVersion | The indicated edition/version is not supported. | UnsupportedVersion |
| UnsupportedCapability | The operation or feature is not supported in this implementation/scope. | MultipleItemRequestUnsupported |
| UnsupportedExtension | Extension identity, version or context is unsupported. | UnknownExtension |
| InvalidDataValue | A recognised value violates its applicable requirements. | InvalidValue |
| InvalidReference | An identifier or scope reference cannot be resolved or is not applicable. | ScopeUnavailable |
| InvalidOperation | A recognised operation is not applicable to the current exchange or state. | ReviewExpired |
| MessageIdentifierConflict | A recognised message identifier is reused with different content. | DuplicateIdentifierDifferentContent |
| ProcessingFailure | A supported, valid operation could not be processed and its effects are known not to have been applied, or a non-blocking subsidiary operation failed. | ApplicationProcessingFailed |
| AuthorizationFailure | The trusted, authenticated source lacks permission for the reported operation. | UnauthorizedOperation |
| MissingRequiredData | Required data are absent. | RequiredValueMissing |
| InvalidDataCombination | Values or elements are individually valid but their combination violates requirements. | IncompatibleValues |
| InvalidExtension | Recognised extension payload fails its applicable structural contract. | InvalidExtensionPayload |

InvalidExtension is a proposed separate classification pending committee review. The registry SHALL identify the parent closed errorType for each standardized errorCode, its definition and recommended help text. Severity is determined from the actual consequence in context, not from the open code alone. An extension-specific open code MAY be published by an external scheme. The core XSD SHALL NOT close the open-code registry by enumeration.

## 6 Broker and scoped communications

This section applies to hub-and-spoke networks and exchanges between such networks. It does not establish general-purpose multi-hop routing, a route history, end-to-end acknowledgement chains or recursive diagnostic propagation.

A broker's successful confirmation of an upstream operation SHALL remain valid notwithstanding a later downstream failure. The broker SHALL maintain the correlation needed for its immediate exchanges. It MAY communicate a consequential downstream diagnostic using Notification when authorized and appropriate; inReplyTo SHALL identify the corresponding upstream message, not an inaccessible downstream message identifier. A diagnostic's supplyingAgencyId and supplyingNetworkId MAY provide authorized attribution. These elements SHALL NOT override the header's protocol parties or constitute a routing instruction. Transparent operation MAY disclose the individual supplier; opaque operation MAY disclose only the network or omit attribution. A broker SHALL NOT disclose a hidden institution through errorPath, helpText or extensions.

A downstream ERROR diagnostic inside a Notification reports the downstream operation's result, not failure to process the Notification. An OK confirmation of that Notification means the diagnostic was successfully received and processed, not that the downstream error was resolved.

For an expired review opportunity, Reject SHALL be implemented by the immediate ERROR confirmation with errorType InvalidOperation and errorCode ReviewExpired when the late operation is not applied. Notify MAY report the late review outcome in a correlated Notification; no expired authority is reinstated. Actual fulfillment events SHALL be reconciled in accordance with broker.md. AgedOut itself remains a review outcome, not an application error.

Where a well-formed, authorized scoped status request was accepted but the requested information is unavailable, the substantive StatusRequestResponse SHALL communicate errorType InvalidReference and errorCode ScopeUnavailable, correlated to the inquiry. Where the inquiry itself cannot be accepted, the immediate ERROR confirmation SHALL report the applicable diagnostic instead. An authorized network inquiry MAY be answered from network-held information or by consulting its current reviewer; an unavailable institution-specific scope SHALL NOT be silently substituted. The local status SHALL NOT be represented as the requested institution's status. The same principle applies to an applicable scoped GeneralInfo/Notification exchange. ScopeUnavailable is not a new fulfillment status.

Assessment of where a request should go next, continued supplier selection after a recoverable downstream failure, practitioner routing and escalation remain application responsibilities. A broker SHALL NOT manufacture an authoritative supplier Unfilled merely to report a processing failure.

## 7 Missing responses and practitioner attention

A missing confirmation is indeterminate, whereas a missing substantive response following OK or WARNING is an outstanding business response. An accepted Renew is not necessarily a successful renewal. An application MAY track outstanding responses and apply local aging or attention requirements; no protocol timer for RenewResponse or generic asynchronous timeout error is introduced.

Where responses or uncertain processing require practitioner attention, applications SHOULD make that condition visible to the responsible operator. Local labels, queues, timers, manual interventions, escalation policy and resolution decisions are not prescribed. An application MAY issue a scoped status inquiry or use humanCommunication to clarify circumstances. Local changes SHALL NOT be represented as changes to another agency's authoritative state. Conditional proposal expiry and supplier review intervals retain their independently specified semantics.

No error-resolution message, error transaction state or independent financial error state is introduced.

## 8 Implementer profile integration

Where an applicable profile is available, profileRef MAY identify its profileId and profileVersion. Both are mandatory if profileRef is present. The reference SHALL be unambiguous in the applicable institution or network context identified by the exchange or diagnostic attribution. If that context is unknown or disclosure is not authorized, the reference SHALL be omitted. Implementations without profile support SHALL remain able to process diagnostics.

UnsupportedCapability MAY prompt retrieval of an applicable profile to diagnose differences in supported workflows, versions, delivery methods, formats, or extensions. It SHALL NOT require a profile lookup or imply the older profile was wrong. A profile MAY advertise a time-to-live (TTL) and its duplicate-recognition period. Profile retrieval, refresh and cache maintenance policies remain outside the protocol's error-handling rules. The precise profile message structures, TTL field and capability declaration will be integrated in the implementer-profile XSD sprint, not invented here.

## 9 Extension diagnostics

The processing level governs extension-specific failures as specified in extensionErrorHandling.md: ignore, bestEffort and mustUnderstand. The common diagnostic structure SHALL apply. A diagnostic-only extension SHALL NOT declare mustUnderstand. On receipt of such a nonconforming diagnostic-only extension the receiver SHALL NOT execute it and SHALL continue processing an otherwise valid core confirmation or diagnostic message. It SHALL NOT generate a confirmation of a confirmation. Ordinary business-message mustUnderstand semantics remain unchanged.

## Annex A (informative) — Examples and review notes

Complete illustrative envelopes and structural tests accompany this draft. The following cases are especially important for committee review.

| Case | Message-level outcome | Diagnostic or resulting action |
|---|---|---|
| Request accepted normally | OK | No errorData. |
| Request accepted while optional extension failed | WARNING | WARNING / UnsupportedExtension / UnknownExtension. |
| Request missing required serviceType | ERROR | MissingRequiredData; RequiredValueMissing; QPath and xsi:nil. |
| Mixed blocking and non-blocking problems | ERROR | Individual ERROR and WARNING severities retained. |
| No valid confirmation | Indeterminate | No fabricated confirmation; local reconciliation. |
| Renew accepted; substantive response absent | OK for Renew | Application tracks response; no invented denial or Error state. |
| Late review response rejected | ERROR | InvalidOperation / ReviewExpired. |
| Accepted scoped status inquiry cannot be answered | OK for inquiry | Correlated StatusRequestResponse with ScopeUnavailable. |
| PALCI accepted request, IDS subsequently fails | Original OK unchanged | Authorized correlated Notification with appropriate supplier/network attribution. |
| Same messageId, different content | ERROR | MessageIdentifierConflict. |
| Unknown open code | Valid diagnostic | Interpret closed classification and severity. |
| Diagnostic-only mustUnderstand extension | Core acknowledgement remains interpretable | Do not execute offending extension; no acknowledgement loop. |

The XSD 1.0 enforces the structure, mandatory diagnostic fields, nil representation, severity and closed errorType values, and mandatory messageId/inReplyTo on confirmations. Conditional inReplyTo for diagnostic-bearing agency messages, severity aggregation, QPath resolution, open-code parent mapping, authority, transparency and correlation are normative application-level checks. The candidate retains the previous XSD 1.0 workflow and does not introduce new lifecycle states. No implementation or live network interoperability test is claimed.

Committee review should confirm the closed classification list, the proposed open-code registry mappings and the distinction between immediate scoped rejection and an unavailable substantive inquiry response. The proposed profile capability names and full profile schema remain separate work. The broker examples prepared before general message identifiers and the 2027 namespace must be migrated during final consolidation; the updated error examples supersede the two provisional error envelopes in brokerMessageChains.md.
