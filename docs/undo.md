# Undo and state reconciliation

**ISO 18626:2027 — Committee discussion draft, 30 December 2026**  
**Status:** Working proposal for informal review; not an adopted amendment.  
**Schema:** No Undo-specific XSD changes are proposed for integration until the committee reviews these scenarios.

## 1 Purpose and scope

Resource sharing systems occasionally record an incorrect business event. An operator may mark a loan as dispatched before it leaves the building, or deliver the wrong electronic document. Automated processing may propagate that event to the other agency, its local circulation system and the patron within seconds.

The question is whether ISO 18626 should support a bounded, mutually agreed correction of an already communicated event, rather than requiring a new transaction or reconciliation outside the protocol.

This proposal is not a general-purpose transaction rollback mechanism. Undo concerns the most recent applicable business event, not an arbitrary earlier point in the transaction history. It does not undo physical movement, retract a downloaded document, revoke a licence, cancel a financial assessment or erase the event history.

The supplying agency remains authoritative for aggregate fulfillment status. No UndoPending, Error or other fulfillment status is introduced. Item identifiers remain event correlation keys, not independently managed transactions.

## 2 Why electronic fulfillment is a difficult test

Physical loans often leave time between recording an event and its downstream consequences. Electronic delivery may compress these actions into a single automated processing sequence:

- The supplier generates a delivery URL and communicates CopyCompleted.
- The requester confirms the protocol message, retrieves the file and closes its local borrowing request.
- Its delivery service makes the file available to the patron and sends a notification.
- The patron retrieves the file and discovers that the document is incorrect.

All of these events can occur before the supplier learns of the error. An electronic loan can similarly be licensed, delivered and opened by the patron within seconds.

A successful protocol confirmation does not imply that the supplied document was correct. A completed local request does not establish that the requesting agency has no further need for fulfillment. Conversely, a protocol Undo cannot guarantee that local software can reopen that request or reverse actions already undertaken.

## 3 Proposed common message identification

The following header convention is intended across the protocol, not solely for Undo. The improved error handling sprint will develop the general confirmation and correlation contract.

| Element | Occurrence | Proposed meaning |
|---|---|---|
| messageId | Mandatory | Opaque identifier assigned by the sending agency, unique within that agency's message identifier space. Present in all six core messages, including confirmations. |
| inReplyTo | Optional | Identifier of the message to which this message responds or refers. Mandatory where the workflow requires explicit correlation, including confirmations and Undo proposals and responses. |

A message identifier SHALL NOT serve as a transaction identifier. Neither the syntax nor the relationship of messageId to an agency's request identifier is prescribed. NNNS-10150-M001 and a UUID are both possible implementations.

A retransmission of the same logical message SHALL preserve its messageId and substantive content. Duplicate receipt SHALL NOT repeat the business effect. A newly originated business event SHALL receive a new messageId.

An intermediary that uses its own identifiers for a separate exchange SHALL maintain the necessary correlation between exchanges. An intermediary SHALL NOT acquire authority over an event merely by forwarding it.

## 4 Candidate Undo workflow

The following rules are proposed for discussion. They are not yet agreed normative text.

### 4.1 Message vocabulary

| Element or value | Occurrence or applicability | Proposed meaning |
|---|---|---|
| Undo | Action or reasonForMessage | Proposes reversal of an identified event originated by the proposing agency. |
| UndoAccepted | Action or reasonForMessage | The responding agency agrees to the proposed reversal and can support the necessary local reconciliation. |
| UndoRejected | Action or reasonForMessage | The responding agency cannot or does not agree to the reversal. |
| undoInfo | Mandatory for Undo | Proposed details of the reversal. |
| proposalExpiresAt | Mandatory within the proposal | UTC date and time at which the proposal expires; reuses the existing conditional-proposal convention. |
| proposedStatus | Optional within the proposal | Proposed resulting supplier fulfillment status, where the event affects that status. |
| humanCommunication | Optional | Explanation intended for human interpretation, including a reason for rejection. |

The structure and placement of undoInfo, and the exact action/reason vocabulary, remain open to committee review. The examples use proposed names, not existing schema declarations. Human communication is shown accompanying structured business messages as previously discussed; the existing note element is retained.

### 4.2 Applicability and consent

The proposal SHALL identify the exact targeted message using inReplyTo. The proposing agency SHALL be the authority for the event being corrected. Either agency MAY ask the other agency to propose an Undo using Notification with humanCommunication.

Only the most recent applicable event MAY be reversed. A later confirmation, human communication or status inquiry does not, by itself, make a business event ineligible. A later dependent business event that prevents consistent reversal makes the proposal ineligible. For example, an earlier volume dispatch cannot be selectively undone after a subsequent dispatch if this would invalidate the aggregate fulfillment history.

Undo SHALL NOT alter fulfillment status until agreed and applied. The receiving agency SHALL distinguish the protocol confirmation from acceptance of the business proposal. An OK confirmation is not UndoAccepted.

For this draft, a supplier-originated Undo uses three business messages: proposal, acceptance and authoritative application (StatusChange with the resulting status). The final StatusChange refers to the acceptance; the acceptance refers to the proposal; the proposal refers to the original event. This chain preserves the identity of the affected event without introducing a separate undo identifier.

An acceptance means that the receiving agency is able to accommodate the proposed correction. It does not independently change the supplier's status. The supplier SHALL revalidate the event before applying the reversal, preserve the original transaction identifiers, and communicate the resulting status.

Rejection or expiry SHALL leave the existing business state unchanged. Acceptance must reach the originating agency before proposalExpiresAt in this candidate model. A duplicate or retransmission SHALL NOT extend the deadline. A fresh proposal MAY be issued if the event remains eligible. Expiry SHALL NOT reverse a correction that has already been validly applied.

If a dependent event arrives while a proposal is outstanding, the agencies must not silently overwrite that event. A proposal that can no longer be safely applied requires explicit reconciliation. The committee should consider whether a narrowly scoped reservation of the affected action is needed during acceptance and application, and how a failed application is communicated. This is an unresolved part of the candidate contract.

The proposed workflow does not require systems to support every type of reversal. Supported events and capabilities could be declared in the implementer profile, rather than assuming that an agency can reopen any completed transaction.

## 5 Scenario A — Wrong PDF after automated copy fulfillment

**Illustrative transaction:** The New School (requester, NNNS-10150) and NYU (supplier, NNU-20482). The example is fictional but represents a common operational failure. Times are illustrative UTC values, not performance requirements.

The supplier has agreed to provide a journal article. It delivers a different article. The requesting agency automatically downloads and forwards the document, notifies the patron, and completes its local record. The patron reports that the wrong article was delivered.

### 5.1 Message and automation sequence

| UTC time | Event | Message ID | inReplyTo | Effective supplier status |
|---|---|---|---|---|
| 14:00:00 | Requester sends Request (Copy) | R-01 | — | — |
| 14:00:01 | Supplier confirms Request | S-01 | R-01 | — |
| 14:03:00 | Supplier sends RequestResponse with WillSupply | S-02 | R-01 | WillSupply |
| 14:03:01 | Requester confirms | R-02 | S-02 | WillSupply |
| 14:05:00 | Supplier sends StatusChange with CopyCompleted and wrong PDF URL | S-03 | — | CopyCompleted |
| 14:05:01 | Requester confirms delivery message | R-03 | S-03 | CopyCompleted |
| 14:05:02 | Requester downloads PDF, closes local request | Local | — | CopyCompleted |
| 14:05:04 | Requester automatically notifies patron | Local | — | CopyCompleted |
| 14:06:10 | Patron finds wrong document | Local | — | CopyCompleted |
| 14:08:00 | Requester sends Notification with humanCommunication | R-04 | S-03 | CopyCompleted |
| 14:08:01 | Supplier confirms Notification | S-04 | R-04 | CopyCompleted |
| 14:10:00 | Supplier verifies error, proposes Undo of S-03; correct article is available | S-05 | S-03 | CopyCompleted |
| 14:10:01 | Requester confirms Undo message | R-05 | S-05 | CopyCompleted |
| 14:12:00 | Requester verifies it can reopen the request; sends UndoAccepted | R-06 | S-05 | CopyCompleted |
| 14:12:01 | Supplier confirms acceptance message | S-06 | R-06 | CopyCompleted |
| 14:12:02 | Supplier applies correction; sends authoritative StatusChange | S-07 | R-06 | WillSupply |
| 14:12:03 | Requester confirms and reconciles its local record | R-07 | S-07 | WillSupply |
| 14:15:00 | Supplier delivers correct PDF, sends new StatusChange | S-08 | — | CopyCompleted |
| 14:15:01 | Requester confirms; correct document is delivered | R-08 | S-08 | CopyCompleted |

The six protocol messages for the Undo negotiation and application are in addition to the notification and corrected delivery. The corrected file has a new delivery reference and message identifier; it is not a retransmission of S-03.

### 5.2 Representative XML messages

These examples use the proposed 2027 namespace. They are illustrative protocol candidates, not schema-validated against the existing XSD. The header elements messageId and inReplyTo and undoInfo are prospective additions.

#### A. Incorrect fulfillment (S-03)

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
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
      <timestamp>2027-01-05T14:05:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-20482</supplyingAgencyRequestId>
      <messageId>S-03</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>CopyCompleted</status>
      <lastChange>2027-01-05T14:05:00Z</lastChange>
    </statusInfo>
    <deliveryInfo>
      <dateSent>2027-01-05T14:05:00Z</dateSent>
      <URL>https://supplier.example.org/delivery/20482-a</URL>
      <serviceType>Copy</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### B. Human request for correction (R-04)

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:08:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-20482</supplyingAgencyRequestId>
      <messageId>R-04</messageId>
      <inReplyTo>S-03</inReplyTo>
    </header>
    <action>Notification</action>
    <humanCommunication>
      <subject>Incorrect article</subject>
      <message>The patron received a different article. Please correct the delivery on this request.</message>
      <language>en</language>
    </humanCommunication>
  </requestingAgencyMessage>
</ISO18626Message>
```

#### C. Supplier proposes Undo (S-05)

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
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
      <timestamp>2027-01-05T14:10:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-20482</supplyingAgencyRequestId>
      <messageId>S-05</messageId>
      <inReplyTo>S-03</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>Undo</reasonForMessage>
    </messageInfo>
    <humanCommunication>
      <subject>Incorrect PDF</subject>
      <message>We have located the correct article. We propose reopening the request so that we can supply it.</message>
      <language>en</language>
    </humanCommunication>
    <undoInfo>
      <proposalExpiresAt>2027-01-05T16:00:00Z</proposalExpiresAt>
      <proposedStatus>WillSupply</proposedStatus>
    </undoInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### D. Requester accepts (R-06)

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:12:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-20482</supplyingAgencyRequestId>
      <messageId>R-06</messageId>
      <inReplyTo>S-05</inReplyTo>
    </header>
    <action>UndoAccepted</action>
  </requestingAgencyMessage>
</ISO18626Message>
```

#### E. Supplier applies correction (S-07)

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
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
      <timestamp>2027-01-05T14:12:02Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-20482</supplyingAgencyRequestId>
      <messageId>S-07</messageId>
      <inReplyTo>R-06</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T14:12:02Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### F. Supplier delivers the correct PDF (S-08)

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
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
      <timestamp>2027-01-05T14:15:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-20482</supplyingAgencyRequestId>
      <messageId>S-08</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>CopyCompleted</status>
      <lastChange>2027-01-05T14:15:00Z</lastChange>
    </statusInfo>
    <deliveryInfo>
      <dateSent>2027-01-05T14:15:00Z</dateSent>
      <URL>https://supplier.example.org/delivery/20482-b</URL>
      <serviceType>Copy</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### G. Confirmation of the Undo proposal (R-05, sent before R-06)

This confirms the message, not the proposed reversal.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:10:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T14:10:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>R-05</messageId>
      <inReplyTo>S-05</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>Undo</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>
```

### 5.3 What if the requester cannot reopen the completed record?

The requester may reject the Undo proposal. CopyCompleted remains the recorded status of the original transaction; its original fulfillment assertion is still known to be disputed. Human correspondence and local exception handling can document the problem.

The agencies can agree outside this candidate workflow to arrange a corrected delivery, or initiate a separate request for the correct article using a new request identifier. A new request does not automatically cancel the original financial assessment. Nor does this draft establish a new right to reopen a closed record by reissuing CopyCompleted.

The supplier and requester must decide what to do with the already delivered incorrect document. Undo cannot remove copies from a patron's device or assert that a document was never received. Revoking a delivery URL, where supported, is a distinct action outside this proposal.

### 5.4 Alternative: corrected electronic delivery without reopening

If the correct PDF can be supplied immediately, is a bilateral Undo necessary? A narrower amendment could allow a correlated correction to the prior delivery while retaining the completed transaction and its identifiers. A requester that has already archived the transaction would still need a way to surface the corrected file to staff or the patron. Financial charges and the prior delivery history would remain separate.

This alternative is not yet defined in the protocol. It also fails to represent the interval during which the supplier cannot fulfill the request correctly if the correct article is not immediately available.

**Question for the committee:** Is the operational problem best solved by general Undo, by a specific corrected-delivery event, or by supporting both? Would implementations be able to act on either?

## 6 Scenario B — Accidental dispatch confirmation (unship)

The supplier has pulled a monograph and marked it Loaned, causing a due date and a borrowing record to be created at the requesting library. Staff discover that the book is still on the packing table: a dispatch was recorded but did not occur. The supplier expects to send it later.

| Step | Business message or local event | Result |
|---|---|---|
| 1 | Supplier communicates WillSupply. | WillSupply |
| 2 | Supplier communicates Loaned and DeliveryInfo with the item identifier, due date and planned shipment information. | Loaned |
| 3 | Requester confirms and creates its expected-loan record. | Loaned |
| 4 | Supplier discovers the item has not left the library. | Loaned |
| 5 | Supplier proposes Undo referring to the specific Loaned message; proposed status WillSupply. | Loaned |
| 6 | Requester confirms receipt and separately accepts the proposal if local reconciliation is possible. | Loaned |
| 7 | Supplier applies the correction and sends correlated StatusChange with WillSupply. | WillSupply |
| 8 | Requester reconciles its expected-loan record and prior due date. | WillSupply |
| 9 | Supplier later dispatches the item; sends a new Loaned message with actual delivery data and due date. | Loaned |

Each protocol business message is confirmed separately. The same transaction identifiers are retained throughout. The original dispatch event is preserved in history but no longer contributes to effective fulfillment. The formerly asserted due date and shipment details cease to describe an active loan; the later dispatch establishes the actual terms. Reversal does not of itself cancel an issued carrier label, insurance policy or charge.

### 6.1 Representative correlated messages

#### Original erroneous Loaned event (S-12)

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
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
      <timestamp>2027-01-05T14:05:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10151</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-20483</supplyingAgencyRequestId>
      <messageId>S-12</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-02-05T14:05:00Z</dueDate>
      <lastChange>2027-01-05T14:05:00Z</lastChange>
    </statusInfo>
    <deliveryInfo>
      <dateSent>2027-01-05T14:05:00Z</dateSent>
      <itemId>39000012345678</itemId>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <shippingInfo>
      <trackingId>EXAMPLE-20483</trackingId>
    </shippingInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### A. Undo of the erroneous Loaned event

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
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
      <timestamp>2027-01-05T14:10:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10151</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-20483</supplyingAgencyRequestId>
      <messageId>S-13</messageId>
      <inReplyTo>S-12</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>Undo</reasonForMessage>
    </messageInfo>
    <humanCommunication>
      <subject>Dispatch recorded in error</subject>
      <message>The book is still at our library. No dispatch has taken place. We propose reversing the reported loan and will ship the item later.</message>
      <language>en</language>
    </humanCommunication>
    <undoInfo>
      <proposalExpiresAt>2027-01-05T16:00:00Z</proposalExpiresAt>
      <proposedStatus>WillSupply</proposedStatus>
    </undoInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### B. Requester acceptance

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:12:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10151</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-20483</supplyingAgencyRequestId>
      <messageId>R-12</messageId>
      <inReplyTo>S-13</inReplyTo>
    </header>
    <action>UndoAccepted</action>
  </requestingAgencyMessage>
</ISO18626Message>
```

#### C. Authoritative correction

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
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
      <timestamp>2027-01-05T14:12:02Z</timestamp>
      <requestingAgencyRequestId>NNNS-10151</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-20483</supplyingAgencyRequestId>
      <messageId>S-14</messageId>
      <inReplyTo>R-12</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T14:12:02Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### 6.2 When unship is not a valid correction

| Circumstance | Proposed treatment |
|---|---|
| The book is still on the packing table; Loaned was transmitted by mistake. | Candidate for Undo. |
| The courier has collected the correct book. | The dispatch actually occurred. Do not use Undo merely to change local workflow state. |
| The requester has received the correct book and has already loaned it to a patron. | The dispatch occurred. Existing recall, return and other applicable procedures remain appropriate. |
| An incorrect physical item has actually been shipped. | The physical movement must still be reconciled; Undo alone cannot resolve custody of that item. |
| A multivolume transaction has subsequent dispatches. | Do not selectively reverse an earlier dispatch in violation of the most recent applicable event rule. If the latest dispatch alone was erroneous, recompute aggregate fulfillment from the remaining effective dispatches. |

This is intended to support correction of an erroneous assertion, not to simulate a physical return before it happens.

## 7 Scenario C — Electronic loan delivered and activated

A supplier sends an LCP licence or link, due date and Loaned. The requester automatically forwards the access information and the patron opens the e-book. The supplier subsequently discovers that the wrong title or edition was supplied.

The requester may ask the supplier to correct fulfillment. In the candidate Undo model the supplier could propose a reversal of the incorrect Loaned event, with WillSupply as the proposed result if it can still fulfill the agreed request.

But this scenario is more complicated than unship. A licence may already be active. The supplier may have committed a concurrent-use entitlement; the patron may have downloaded content. Undo SHALL NOT be equated with licence revocation, an LCP return, or termination of a patron's access. Actual licence management and effective access are reconciled separately. An ISO correction cannot itself guarantee these actions succeeded.

| Moment | Possible local automation | Protocol consequence |
|---|---|---|
| Delivery accepted | Borrowing record created; access credentials forwarded | Loaned |
| Seconds later | Patron opens licensed title | Remains Loaned |
| Wrong title identified | Staff or system raises exception | Notification; no implied status change |
| Correction agreed and applied | Access problem is addressed separately; transaction can be reopened if supported | WillSupply |
| Correct title supplied | New access information and due date are communicated | Loaned |

If effective licence reconciliation or local transaction reopening cannot be accomplished, the agency may reject the proposal. A new request or other operational resolution may be required.

**Question for the committee:** Should electronic loan Undo be supported at all, or should it be limited to cases before access is activated? Should the protocol distinguish the correction of fulfillment from the management of the already delivered licence, as proposed here?

## 8 Requester-originated corrections

The requester may also report an event incorrectly. For example, it may send Received for the wrong physical item or report a return dispatch that did not occur. It is the authority for its own assertion, but not for the supplier's fulfillment status.

The same proposal and correlation model can identify the originating requester event. However, if reversing that event leaves the supplier's aggregate status unchanged, a supplier StatusChange alone is not adequate evidence that the reversal was applied.

The committee should choose an explicit business completion mechanism before defining this portion of the schema. Possibilities include a correlated application notification or a distinct UndoApplied response. Neither has been adopted. A simple OK confirmation must not be mistaken for a business decision or an application-completion event.

## 9 Reconciliation boundaries

The correction concerns the effective business event, while the original event and subsequent agreement remain available for correlation. It is not a database rollback specification.

| Concern | Proposed boundary |
|---|---|
| State authority | Supplier remains authoritative for aggregate fulfillment. |
| Local circulation, inventory and workflow records | Each agency manages its own reconciliation. Inability to reconcile is a legitimate reason to reject. |
| Financial assessment, payment and refund | Existing financial messages apply; Undo does not automatically settle or reverse charges. |
| Accepted conditions | Remain effective unless separately revised under the applicable workflow. |
| Duplicate delivery / duplicate Undo | The existing message ID is reused only for identical logical retransmission; do not repeat effects. |
| Lost response or uncertain application | Explicit correlation, retransmission and suitable status or business inquiries. A status inquiry alone cannot prove application of an event with no aggregate status change. General recovery requirements belong in the error handling sprint. |
| Brokered transactions | Intermediaries preserve event identity or unambiguous correlation and relay authorized decisions; an opaque broker may be unable to expose or reconcile an eligible event. |
| Proposal expiry or rejection | No implicit acceptance, no new fulfillment state and no automatic reversal. |
| Patron notifications and downloaded content | The protocol cannot retract an already sent notification or erase a downloaded file. |

## 10 Committee review questions

1. **Practical need:** How frequently do incorrect dispatch, wrong-file delivery and erroneous receipt or return actions occur in deployed systems?
2. **Compressed workflows:** Can an application process a new business message on an automatically completed copy request? Can it reopen the same local transaction and retain both protocol request identifiers? Can an ILS or delivery platform accept the corrected document without duplicating patron notifications, fulfillment or fees?
3. **Scope:** Is a most-recent-applicable-event rule sufficient? Which events can realistically be reversed, and which must be addressed through existing business workflows?
4. **Electronic fulfillment:** Would the narrower corrected-delivery alternative handle more cases with less implementation burden than general Undo? Does it handle the period when correct fulfillment is not immediately available?
5. **Unship:** Can systems reverse an erroneous Loaned event before physical dispatch and reconcile circulation records, due dates and item information?
6. **Consent and completion:** Is bilateral agreement necessary in all supported cases? Can approval be automatic where the receiving application knows it can reconcile? Is a distinct application-completion message needed for both directions?
7. **Timing:** Is a shared proposalExpiresAt sufficient? How should implementations handle late acceptance, a conflicting dependent event, or failure after acceptance but before the authoritative correction?
8. **Interoperability:** Should implementer profiles disclose supported Undo events and corrected-delivery capabilities? How would mixed-version or brokered systems handle an unsupported proposal?
9. **Correlation:** Does mandatory messageId across all six core messages provide sufficient identity, with inReplyTo for correlated messages? Are additional identifiers necessary in any of these cases?
10. **Fallback:** Should the standard instead leave reconciliation to human correspondence and new requests wherever current implementations cannot reopen completed transactions?

## 11 Recommendation for review

Retain the common message identification requirement as a cross-protocol design decision to be coordinated with improved error handling. Keep the Undo workflow provisional until implementers have evaluated the cases above.

Do not introduce a new general error status, arbitrary status rollback, per-item lifecycle states or an implicit financial reversal. Do not prescribe a local application's database or user interface.

The committee should evaluate the business requirement and implementation cost before deciding whether the schema needs a general Undo mechanism, a limited electronic delivery correction, or both.
