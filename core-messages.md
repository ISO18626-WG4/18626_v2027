# ISO 18626 — Core messages and structures

**Target:** ISO 18626:2027  
**Reference:** Consolidated candidate (through error handling and implementer profiles)  
**Reference date:** 2026-12-30  
**Source XSD:** `ISO-18626-2027.xsd`  
**SHA-256:** `70e807a75ab9c0ae28cd2336480ade01c68cd4cc8fac5fccb7799b0f5875ccea`  
**Companion:** [core-elements.md](core-elements.md)

> Working reference, not an adopted standard. The schema grammar below is generated from the named source XSD. Applicable WG4 draft requirements determine message semantics and application-level conformance. Discussion topics not yet encoded in the schema are not included as implemented structures.

## Reading the reference

- Mandatory and Optional without Repeatable mean non-repeatable. Repeatable means more than one occurrence is permitted; Mandatory, repeatable means at least one occurrence is required.
- SEQUENCE is ordered. CHOICE selects one alternative per occurrence of that choice. Cardinalities on nested branches apply only when their containing branch is selected.
- A named type or global element reference resolves to its declaration; `xs:` denotes built-in XML Schema types. A global declaration does not itself prescribe occurrence within a message.
- XML spelling and case are preserved. Schema qualification rules apply to elements and attributes.
- XSD-valid does not necessarily imply protocol-conformant: authorization, actor ownership, identity, state, chronology, identifier correlation, financial and other cross-message semantics are application rules.

## 1. Message inventory

The candidate contains six transaction message/confirmation types and three implementer profile message/confirmation types. The common profile confirmation is an integration proposal pending committee review. In brokered exchange, these directions denote the logical parties, not necessarily the direct network transport endpoint.

| Message | Direction | Function |
|---|---|---|
| `request` | Requesting → Supplying | Establish the requested resource, service, parties, destination and applicable initial terms. |
| `requestConfirmation` | Supplying → Requesting | Acknowledge receipt/processing of the request message; not a promise to supply. |
| `supplyingAgencyMessage` | Supplying → Requesting | Report supplier response, fulfillment state, dispatch, return information, conditional decision/proposal or financial update. Communicate loss, damage, recovery and replacement information as applicable. |
| `supplyingAgencyMessageConfirmation` | Requesting → Supplying | Acknowledge a supplying-agency message; not acceptance of its proposed terms or verification of financial settlement. |
| `requestingAgencyMessage` | Requesting → Supplying | Communicate a requester action such as receipt, return dispatch, status request, conditional decision or financial notification. Communicate loss, damage, recovery and replacement information as applicable. |
| `requestingAgencyMessageConfirmation` | Supplying → Requesting | Acknowledge the requesting-agency message; not necessarily the business outcome of the requested action. |
| `implementerProfileRequest` | Profile requester → Profile provider | Request an applicable implementation profile, scoped by agency and, where applicable, network. |
| `implementerProfileResponse` | Profile provider → Profile requester | Return the applicable profile or a substantive profileUnavailable result; independent of ILL transaction state. |
| `implementerProfileConfirmation` | Receiver → Sender | Proposed shared confirmation for either profile message. No ILL request identifier is required; inReplyTo identifies the acknowledged message. |

## 2. XML envelope

- Target namespace: `http://illtransactions.org/2027/iso18626`.
- Element qualification: `qualified`.
- Attribute qualification: `qualified`.
- The version attribute is required and typed as a string; the XSD does not restrict it to a single literal. This working revision uses `2027` in examples.
- Exactly one of the message elements is carried per envelope.

### `ISO18626Message`

Declaration: element; XSD line 186.

```text
SEQUENCE [Mandatory]
  CHOICE [Mandatory]
    request [Mandatory] : ref
    requestConfirmation [Mandatory] : ref
    supplyingAgencyMessage [Mandatory] : ref
    supplyingAgencyMessageConfirmation [Mandatory] : ref
    requestingAgencyMessage [Mandatory] : ref
    requestingAgencyMessageConfirmation [Mandatory] : ref
    implementerProfileRequest [Mandatory] : ref
    implementerProfileResponse [Mandatory] : ref
    implementerProfileConfirmation [Mandatory] : ref
@version [required] : xs:string (namespace-qualified)
```

## 3. Message structures

Top-level grammar is shown in actual schema order. Shared element and named-type definitions are in the companion reference; headers are also shown below.

### `request`

Declaration: element; XSD line 209.

Establish the requested resource, service, parties, destination and applicable initial terms.

```text
SEQUENCE [Mandatory]
  header [Mandatory] : type_requestHeader
  bibliographicInfo [Mandatory] : ref
  publicationInfo [Optional] : ref
  serviceInfo [Mandatory] : ref
  supplierInfo [Optional, repeatable] : ref
  requestedDeliveryInfo [Optional, repeatable] : ref
  requestingAgencyInfo [Mandatory] : ref
  patronInfo [Optional] : ref
  billingInfo [Optional] : ref
  conditionInfo [Optional] : ref
  financialInfo [Optional] : ref
  extensions [Optional] : type_extensions
```

### `requestConfirmation`

Declaration: element; XSD line 228.

Acknowledge receipt/processing of the request message; not a promise to supply.

```text
SEQUENCE [Mandatory]
  confirmationHeader [Mandatory] : ref
  errorData [Optional, repeatable] : ref
  extensions [Optional] : type_extensions
```

### `supplyingAgencyMessage`

Declaration: element; XSD line 238.

Report supplier response, fulfillment state, dispatch, return information, conditional decision/proposal or financial update. Communicate loss, damage, recovery and replacement information as applicable.

```text
SEQUENCE [Mandatory]
  header [Mandatory] : type_supplyingAgencyMessageHeader
  scope [Optional] : ref
  messageInfo [Mandatory] : ref
  errorData [Optional, repeatable] : ref
  humanCommunication [Optional] : ref
  undoInfo [Optional] : ref
  statusInfo [Optional] : ref
  supplierInfo [Optional] : ref
  supplierReviewInfo [Optional] : ref
  reportedStatusInfo [Optional] : ref
  retryInfo [Optional] : ref
  deliveryInfo [Optional] : ref
  shippingInfo [Optional] : ref
  returnInfo [Optional] : ref
  returnedItems [Optional] : ref
  itemRefs [Optional] : ref
  lostInfo [Optional] : ref
  damagedInfo [Optional] : ref
  replacementInfo [Optional, repeatable] : ref
  CHOICE [Optional]
    conditionInfo [Mandatory] : ref
    conditionSetId [Mandatory] : ref
  financialInfo [Optional] : ref
  extensions [Optional] : type_extensions
```

### `supplyingAgencyMessageConfirmation`

Declaration: element; XSD line 270.

Acknowledge a supplying-agency message; not acceptance of its proposed terms or verification of financial settlement.

```text
SEQUENCE [Mandatory]
  confirmationHeader [Mandatory] : ref
  reasonForMessage [Optional] : type_reasonForMessage
  errorData [Optional, repeatable] : ref
  extensions [Optional] : type_extensions
```

### `requestingAgencyMessage`

Declaration: element; XSD line 281.

Communicate a requester action such as receipt, return dispatch, status request, conditional decision or financial notification. Communicate loss, damage, recovery and replacement information as applicable.

```text
SEQUENCE [Mandatory]
  header [Mandatory] : type_requestingAgencyMessageHeader
  scope [Optional] : ref
  action [Mandatory] : ref
  note [Optional] : xs:string
  errorData [Optional, repeatable] : ref
  humanCommunication [Optional] : ref
  undoInfo [Optional] : ref
  itemRefs [Optional] : ref
  shippingInfo [Optional] : ref
  shippingLabel [Optional, repeatable] : ref
  lostInfo [Optional] : ref
  damagedInfo [Optional] : ref
  replacementInfo [Optional, repeatable] : ref
  CHOICE [Optional]
    conditionInfo [Mandatory] : ref
    conditionSetId [Mandatory] : ref
  financialInfo [Optional] : ref
  extensions [Optional] : type_extensions
```

### `requestingAgencyMessageConfirmation`

Declaration: element; XSD line 307.

Acknowledge the requesting-agency message; not necessarily the business outcome of the requested action.

```text
SEQUENCE [Mandatory]
  confirmationHeader [Mandatory] : ref
  action [Optional] : ref
  errorData [Optional, repeatable] : ref
  extensions [Optional] : type_extensions
```

### `implementerProfileRequest`

Declaration: element; XSD line 1718.

Request an applicable implementation profile, scoped by agency and, where applicable, network.

```text
SEQUENCE [Mandatory]
  header [Mandatory] : type_implementerProfileRequestHeader
  extensions [Optional] : type_extensions
```

### `implementerProfileResponse`

Declaration: element; XSD line 1727.

Return the applicable profile or a substantive profileUnavailable result; independent of ILL transaction state.

```text
SEQUENCE [Mandatory]
  header [Mandatory] : type_implementerProfileResponseHeader
  CHOICE [Mandatory]
    implementerProfile [Mandatory] : type_implementerProfile
    profileUnavailable [Mandatory] : type_profileUnavailable
  extensions [Optional] : type_extensions
```

### `implementerProfileConfirmation`

Declaration: element; XSD line 2302.

Proposed shared confirmation for either profile message. No ILL request identifier is required; inReplyTo identifies the acknowledged message.

```text
SEQUENCE [Mandatory]
  confirmationHeader [Mandatory] : type_implementerProfileConfirmationHeader
  errorData [Optional, repeatable] : ref
  extensions [Optional] : type_extensions
```

## 4. Header structures

Transaction IDs identify ILL transactions. messageId identifies a particular message; inReplyTo correlates a reply or confirmation to that message. Profile exchanges have no ILL transaction identifiers. Confirmations distinguish timestampReceived from their own timestamp. Actor and identifier validation remain application responsibilities.

### `type_requestHeader`

Declaration: complexType; XSD line 1013.

```text
SEQUENCE [Mandatory]
  supplyingAgencyId [Optional] : ref
  requestingAgencyId [Mandatory] : ref
  requestingNetworkId [Optional] : type_agencyId
  supplyingNetworkId [Optional] : type_agencyId
  consortialId [Optional] : ref
  multipleItemRequestId [Optional] : ref
  timestamp [Mandatory] : ref
  requestingAgencyRequestId [Mandatory] : ref
  GROUP group_messageCorrelation [Mandatory]
  requestingAgencyAuthentication [Optional] : ref
```

### `type_supplyingAgencyMessageHeader`

Declaration: complexType; XSD line 1312.

```text
SEQUENCE [Mandatory]
  supplyingAgencyId [Mandatory] : ref
  requestingAgencyId [Mandatory] : ref
  requestingNetworkId [Optional] : type_agencyId
  supplyingNetworkId [Optional] : type_agencyId
  timestamp [Mandatory] : ref
  requestingAgencyRequestId [Mandatory] : ref
  supplyingAgencyRequestId [Optional] : ref
  GROUP group_messageCorrelation [Mandatory]
  extensions [Optional] : type_extensions
```

### `type_requestingAgencyMessageHeader`

Declaration: complexType; XSD line 1054.

```text
SEQUENCE [Mandatory]
  supplyingAgencyId [Mandatory] : ref
  requestingAgencyId [Mandatory] : ref
  requestingNetworkId [Optional] : type_agencyId
  supplyingNetworkId [Optional] : type_agencyId
  consortialId [Optional] : ref
  timestamp [Mandatory] : ref
  requestingAgencyRequestId [Mandatory] : ref
  supplyingAgencyRequestId [Optional] : ref
  GROUP group_messageCorrelation [Mandatory]
  requestingAgencyAuthentication [Optional] : ref
  extensions [Optional] : type_extensions
```

### `type_implementerProfileRequestHeader`

Declaration: complexType; XSD line 1740.

```text
SEQUENCE [Mandatory]
  supplyingAgencyId [Mandatory] : type_agencyId
  requestingAgencyId [Mandatory] : type_agencyId
  requestingNetworkId [Optional] : type_agencyId
  supplyingNetworkId [Optional] : type_agencyId
  timestamp [Mandatory] : ref
  messageId [Mandatory] : ref
```

### `type_implementerProfileResponseHeader`

Declaration: complexType; XSD line 1751.

```text
SEQUENCE [Mandatory]
  supplyingAgencyId [Mandatory] : type_agencyId
  requestingAgencyId [Mandatory] : type_agencyId
  requestingNetworkId [Optional] : type_agencyId
  supplyingNetworkId [Optional] : type_agencyId
  timestamp [Mandatory] : ref
  messageId [Mandatory] : ref
  inReplyTo [Mandatory] : ref
```

### `type_implementerProfileConfirmationHeader`

Declaration: complexType; XSD line 2312.

```text
SEQUENCE [Mandatory]
  supplyingAgencyId [Optional] : ref
  requestingAgencyId [Optional] : ref
  requestingNetworkId [Optional] : type_agencyId
  supplyingNetworkId [Optional] : type_agencyId
  timestamp [Mandatory] : ref
  timestampReceived [Mandatory] : ref
  messageStatus [Mandatory] : type_messageStatus
  messageId [Mandatory] : ref
  inReplyTo [Mandatory] : ref
```

### `confirmationHeader`

Declaration: element; XSD line 782.

```text
SEQUENCE [Mandatory]
  supplyingAgencyId [Optional] : ref
  requestingAgencyId [Optional] : ref
  timestamp [Mandatory] : ref
  requestingAgencyRequestId [Optional] : ref
  timestampReceived [Mandatory] : ref
  messageStatus [Mandatory] : type_messageStatus
  messageId [Mandatory] : ref
  inReplyTo [Mandatory] : ref
```

## 5. Shared workflow conventions (informative)

| Mechanism | Interpretation |
|---|---|
| Confirmation | OK acknowledges successful processing; WARNING acknowledges successful processing with diagnostics; ERROR reports non-application with diagnostics. INDETERMINATE is a local observation of missing or unusable confirmation, not a transmitted messageStatus. Confirmation does not establish downstream delivery or substitute for a business response. |
| Supplier `statusInfo` | Optional at schema level; required for status changes, status inquiries, initial responses and other status-required workflows. Omission asserts no fulfillment status and preserves previously established status information. |
| Requester `action` | Requester-originated operation or event; it is not a supplier status. |
| `conditionInfo` | A proposed complete set of terms; conditional negotiation occurs under the agreed framework. |
| `conditionSetId` directly in an agency message | References the relevant proposal for a decision; not an independent agreement wrapper. |
| `financialInfo` | Incremental assessment or settlement information; absent data is not cancellation. |
| `itemRefs` / `returnedItems` | Physical-item event correlation, not independent transaction IDs. |
| `shippingInfo` | Outbound, return or onward shipment reporting; group membership and tracking references are transaction-specific. |
| `extensions` | Optional namespace-qualified extension payloads with processing-level semantics. |
| Broker review and scope | supplierReviewInfo and reportedStatusInfo are distinct from the transaction lifecycle state; scope identifies the intended audience. |
| Human communication | Optional human-directed correspondence; Notification when sent independently. Does not substitute for a business operation. |
| Undo and conversion | undoInfo identifies the applicable event. Conversion and retry are separate mechanisms; retain original request and correlation. |
| Implementer profile | Advertise application capabilities in applicable institutional/network context, not local circulation policy. ttl and messageReplayRetentionPeriod are optional; profile confirmation remains a proposed integration. |
| `DeclaredLost` | Supplier-authoritative escalation; does not release return obligations or establish financial settlement. |
| `Found` / `ClaimReturned` | Recovery is reported by either agency using its designated code list; the requester may also claim prior return. Neither automatically confirms receipt. |
| `replacementInfo` | Replacement arrangement events, distinct from original return receipt, fulfillment status and financial settlement. |
| Electronic lending | Existing Loan service type; supplier-authoritative due date, renewal, recall and completion. Optional accessInfo carries resource-specific credentials and/or an opaque patron reference and notified printing/copying limits. |
| Shipping | Optional prepaid labels do not establish dispatch; item-level coverage and actual shipment events are distinct from financial charges. Shared physicalAddress carries an optional scoped destination libraryCode. |

### Scope of current working XSD

This cumulative candidate encodes extensions, conditionals, financials, multi-volume, lost/damaged, optional statusInfo, electronic lending, shipping/tracking, broker scope, human communication, message correlation, undo, transfer, request conversion/retry, error handling and implementer profiles. Profile confirmation is a proposed integration. Normative reconciliation and committee review remain outstanding.

## 6. Updating this reference

Regenerate both references from the same consolidated schema revision using `generate_core_reference.py`. Review changes to workflow guidance and message direction separately; the generator preserves XSD grammar, not the entire normative prose. Do not hand-edit generated grammar blocks.
