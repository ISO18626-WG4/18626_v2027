# Status information in the Supplying Agency Message

**ISO 18626:2027 — Working draft v0.1, 29 December 2026**

**Source proposal:** Jakub Skoczen, Proposed ISO18626 Extensions, issue 8 (CrossLink committee feedback register CL-08).  
**Schema baseline:** `ISO-18626-2027-lostDamaged.xsd`.  
**Candidate schema:** `ISO-18626-2027-statusInfo.xsd`.

Clauses 1–4 are proposed normative text. Annex A is informative. Annex B records the integration of this amendment with the preceding working proposals. This amendment is cumulative; the preceding topic-specific schema and proposal files remain snapshots of their respective branches.

## 1 Scope

This clause specifies the occurrence and semantics of statusInfo within the Supplying Agency Message. It applies to messages communicating fulfillment status, responses to requesting agency actions, independent notifications, conditional negotiation, physical item events, financial information and replacement information.

The Supplying Agency Message SHALL contain header and messageInfo as specified elsewhere in this standard.

The statusInfo element MAY be omitted where the message does not communicate a fulfillment status and no applicable workflow requires the status to be reported.

## 2 Structure of statusInfo

| Element | Occurrence | Description |
|---|---|---|
| `statusInfo` | 0..1 | Supplying agency fulfillment status and associated status information. |

Where included, statusInfo SHALL contain its required components. The structure of statusInfo is unchanged.

| Component | Occurrence within statusInfo | Description |
|---|---|---|
| `status` | 1 | Applicable fulfillment status of the transaction. |
| `expectedDeliveryDate` | 0..1 | Expected date and time of delivery. |
| `dueDate` | 0..1 | Date and time by which supplied material is due. |
| `lastChange` | 1 | Date and time of the last change to the reported fulfillment status. |
| `extensions` | 0..1 | Information provided under the extension provisions. |

An agency SHALL NOT transmit an empty statusInfo element or an empty, unknown or fictitious status in place of omitting statusInfo. If dueDate, expectedDeliveryDate or a statusInfo-scoped extension is communicated, statusInfo SHALL contain its required status and lastChange.

The supplying agency remains authoritative for the fulfillment status of the transaction in the context of the relevant supplying agency and request identifiers.

## 3 Semantics

### 3.1 Omission and unchanged status

Omission of statusInfo indicates that no fulfillment status is asserted by the message. It SHALL NOT clear, replace or invalidate previously established status information for the transaction, including the existing status, its lastChange, and any dates previously communicated. It SHALL NOT imply a status transition, cancellation or fulfillment closure.

A Supplying Agency Message communicating a financial event, replacement event, recovery event or other notification without a fulfillment status change MAY omit statusInfo, provided no applicable requirement calls for status information.

Where the supplying agency elects to include statusInfo without a change to fulfillment status, it SHALL communicate the applicable existing status and the corresponding lastChange. A new notification timestamp SHALL NOT be substituted for lastChange solely because the message is new. A change to dueDate or other progress information without a fulfillment status change SHALL NOT itself be reported as a new fulfillment status transition.

Where statusInfo is included and a fulfillment status genuinely changes, the supplying agency SHALL communicate the resulting status and its corresponding lastChange.

### 3.2 Required occurrence

The optional schema occurrence of statusInfo SHALL NOT relieve the supplying agency of a requirement to report the status or resulting status under an applicable workflow.

| ReasonForMessage or message circumstances | statusInfo occurrence |
|---|---|
| `RequestResponse` | SHALL be present to communicate the initial supplier response and resulting fulfillment status. |
| `StatusRequestResponse` | SHALL be present to communicate the supplier's current fulfillment status. |
| `StatusChange` | SHALL be present to communicate the changed status and lastChange. |
| `ConditionsAccepted`, `ConditionsRejected`, `CounterProposal`, `ConditionsWithdrawn` | SHALL be present where communicating the resulting status required by the conditional negotiation workflow. The current conditional negotiation proposal requires a resulting status for these supplier decisions. |
| `RenewResponse` | SHALL be present where fulfillment status changes, where a revised dueDate is communicated, or where the applicable renewal workflow requires status information. Otherwise MAY be omitted when the response communicates its outcome without a fulfillment status assertion. |
| `CancelResponse` | SHALL be present where cancellation changes fulfillment status or where the applicable cancellation workflow requires a resulting status. Otherwise MAY be omitted when the response communicates its outcome without a fulfillment status assertion. |
| `Found` | SHALL be present when supplier recovery changes fulfillment status; otherwise MAY be omitted. |
| `Notification` | MAY be omitted for notifications that do not change fulfillment status and do not require status information under another applicable workflow. |
| Any reasonForMessage | SHALL be present when a genuine fulfillment status change is communicated, or when required by the applicable business rules. |

A status-changing event using a specific reasonForMessage, such as Found, SHALL communicate the resulting status in that message. An additional StatusChange message is not required solely to repeat that status transition.

A status inquiry response SHALL state the current status of the relevant supplier transaction, not the state of a different transaction. An overdue or completed transaction SHALL NOT revert to RequestReceived merely because a subsequent notification is sent.

NOTE — A message that does not assert fulfillment status may communicate information associated with an earlier supplier transaction through a broker, subject to the applicable routing, identity and authorization rules. This clause does not establish new broker routing or asynchronous error mechanisms.

### 3.3 Independent events

The absence of statusInfo SHALL NOT change the meaning or required contents of financialInfo, replacementInfo, lostInfo, damagedInfo, itemRefs, returnedItems, conditionInfo or other applicable sections.

A financial assessment, adjustment, waiver, payment or settlement SHALL NOT in itself determine fulfillment status. A replacement report or replacement acceptance SHALL NOT in itself change original-material fulfillment status. A supplier recovery report without confirmed return receipt SHALL NOT be treated as receipt of original material.

Where a partial dispatch or return, loss declaration or recovery event changes the applicable aggregate fulfillment status, statusInfo SHALL be present. Where an event does not change the aggregate status, the supplying agency MAY communicate the event without repeating statusInfo, provided the applicable workflow permits omission.

### 3.4 Validation and interoperability

XML schema validation establishes the permitted structural occurrence of statusInfo and the required fields inside it. Implementations SHALL additionally validate the requirement for statusInfo in the context of reasonForMessage, the applicable transaction workflow, and the status information being communicated.

Omission SHALL NOT be considered a successful response to a status inquiry. A receiver SHALL NOT infer a fulfillment transition from omission or from another independent event unless the applicable protocol rules expressly communicate that transition.

Existing messages containing valid statusInfo remain structurally valid under this amendment. Implementations exchanging messages under a previous version or profile that requires statusInfo SHALL use the applicable version or profile requirements. No negotiated capability mechanism is introduced by this amendment.

## 4 Schema amendment

Within the sequence of supplyingAgencyMessage:

```xml
<xs:element ref="statusInfo" minOccurs="0"/>
```

This replaces the existing required reference. No change is made to the statusInfo declaration, its internal cardinalities, code lists, message headers, confirmations or other message structures.

---

## Annex A (informative) — Examples

### A.1 Financial notification after completion

The supplier communicates a USD 25 outstanding processing assessment after the loan has been closed. The already established fulfillment status and lastChange are not repeated.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626"
    xmlns:ill="http://illtransactions.org/2013/iso18626"
    ill:version="2027">
    <supplyingAgencyMessage>
        <header>
            <supplyingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnu</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </requestingAgencyId>
            <timestamp>2026-12-29T16:00:00Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <supplyingAgencyRequestId>NYU-ILL-98765</supplyingAgencyRequestId>
        </header>
        <messageInfo>
            <reasonForMessage>Notification</reasonForMessage>
        </messageInfo>
        <financialInfo>
            <currencyCode>USD</currencyCode>
            <lineItems>
                <lineItem>
                    <lineItemId>CHG-002</lineItemId>
                    <costType>Processing</costType>
                    <monetaryValue>25.00</monetaryValue>
                    <chargeStatus>Outstanding</chargeStatus>
                </lineItem>
            </lineItems>
            <totalAmount>25.00</totalAmount>
            <financialStatus>Outstanding</financialStatus>
        </financialInfo>
    </supplyingAgencyMessage>
</ISO18626Message>
```

### A.2 Replacement acceptance without a fulfillment status change

The following are selected message sections following the header of a Supplying Agency Message. The original loan has already been completed without return. A replacement is accepted and the applicable replacement charge waived; a separate USD 25 processing charge remains outstanding.

```xml
<messageInfo xmlns="http://illtransactions.org/2013/iso18626">
    <reasonForMessage>Notification</reasonForMessage>
</messageInfo>
<replacementInfo xmlns="http://illtransactions.org/2013/iso18626">
    <replacementId>REP-001</replacementId>
    <replacementStatus>Accepted</replacementStatus>
    <itemRefs>
        <itemId>32101098765432</itemId>
    </itemRefs>
    <appliesToLineItemId>CHG-001</appliesToLineItemId>
</replacementInfo>
<financialInfo xmlns="http://illtransactions.org/2013/iso18626">
    <currencyCode>USD</currencyCode>
    <lineItems>
        <lineItem>
            <lineItemId>CHG-001</lineItemId>
            <chargeStatus>Waived</chargeStatus>
        </lineItem>
    </lineItems>
    <adjustments>
        <adjustment>
            <adjustmentId>ADJ-001</adjustmentId>
            <appliesToLineItemId>CHG-001</appliesToLineItemId>
            <revisedAmount>0.00</revisedAmount>
        </adjustment>
    </adjustments>
    <totalAmount>25.00</totalAmount>
</financialInfo>
```

### A.3 Recovery with and without a status change

A supplier locates and confirms receipt of one volume from a previously lost two-volume loan. The other declared-lost volume remains outstanding; the aggregate DeclaredLost status does not change. The supplier may omit statusInfo.

```xml
<messageInfo xmlns="http://illtransactions.org/2013/iso18626">
    <reasonForMessage>Found</reasonForMessage>
</messageInfo>
<returnedItems xmlns="http://illtransactions.org/2013/iso18626">
    <itemId>B1</itemId>
</returnedItems>
<itemRefs xmlns="http://illtransactions.org/2013/iso18626">
    <itemId>B1</itemId>
</itemRefs>
```

When the supplying agency subsequently confirms receipt of the remaining item and ordinary completion requirements have been met, it communicates the resulting LoanCompleted status. This example assumes the final item was also previously declared lost and has been located and confirmed received.

```xml
<messageInfo xmlns="http://illtransactions.org/2013/iso18626">
    <reasonForMessage>Found</reasonForMessage>
</messageInfo>
<statusInfo xmlns="http://illtransactions.org/2013/iso18626">
    <status>LoanCompleted</status>
    <lastChange>2026-12-30T15:30:00Z</lastChange>
</statusInfo>
<returnedItems xmlns="http://illtransactions.org/2013/iso18626">
    <itemId>B2</itemId>
</returnedItems>
<itemRefs xmlns="http://illtransactions.org/2013/iso18626">
    <itemId>B2</itemId>
</itemRefs>
```

A report of recovery alone is not a return receipt.

### A.4 Status inquiry

The supplying agency responds to a requester StatusRequest. The previous status and original lastChange are required even though the status has not changed.

```xml
<messageInfo xmlns="http://illtransactions.org/2013/iso18626">
    <reasonForMessage>StatusRequestResponse</reasonForMessage>
</messageInfo>
<statusInfo xmlns="http://illtransactions.org/2013/iso18626">
    <status>DeclaredLost</status>
    <lastChange>2026-12-29T14:00:00Z</lastChange>
</statusInfo>
```

## Annex B — Integration and transition review (draft only)

This is a working-group integration record, not additional normative text. The following rules supersede conflicting requirements for mandatory statusInfo in earlier proposal snapshots when incorporated into the consolidated edition. Earlier branch schemas and standalone tests remain unchanged, so the incremental pull requests retain reproducibility.

| Proposal and location | Review and consolidated amendment |
|---|---|
| conditionals.md §§7.1, 7.3 and 9.1 | Retain messageInfo/reasonForMessage; statusInfo/lastChange remains required whenever statusInfo is present. StatusRequestResponse and resulting fulfillment statuses for supplier proposals and decisions remain mandatory under the conditional workflow. Remove the implication that statusInfo is globally mandatory. A progress update with unchanged status may omit statusInfo when reporting its information outside that section; a statusInfo-scoped extension requires its enclosing statusInfo. |
| financials.md §10, message and notification semantics | Replace the sentence requiring both messageInfo and statusInfo with: “Supplier messages SHALL contain messageInfo. A financial-only Notification MAY omit statusInfo where no fulfillment status change is communicated and no applicable workflow requires it. Where statusInfo is included and fulfillment status has not changed, lastChange SHALL retain its established value.” Keep statusInfo in fulfillment-linked prepayment/dispatch and closure messages where a genuine status transition occurs. |
| multivol.md §§6 and 6.1–6.2 | Preserve PartiallyLoaned, PartiallyReturned, Loaned and LoanCompleted reporting when the aggregate status changes. Where newly returnedItems or other physical-item events do not alter the aggregate status, the supplying agency MAY omit statusInfo, provided the applicable workflow permits omission. returnedItems remains a return-receipt event, not an independent item lifecycle. |
| lostDamaged.md §§2.3, 3.5.2, 4.2 and 7.1 | For Found without a change of fulfillment status, enable omission while retaining the existing status/lastChange at the receiver. Found with a change SHALL include statusInfo. DeclaredLost and terminal closure transitions require statusInfo. An unchanged aggregate declaration may accompany return reports without restating statusInfo. Replacement-only Notification MAY omit statusInfo. Annex A.5 replacement acceptance is equivalently represented by example A.2 above; no repeated CompletedWithoutReturn is required. |

The candidate changes only one XSD occurrence. Application-level rules for required statusInfo have tests separate from XSD validation. The application test helper models declared context (whether a fulfillment transition or date/status-scoped update is being reported); it is not a complete transaction engine and cannot determine that context from a message alone.

Issue CL-08 is addressed in this candidate schema and amendment, subject to WG4 review and implementer profile/older-version compatibility decisions. No new Error status or asynchronous error event, broker identity structure, electronic lending code or shipping feature is introduced by this amendment.
