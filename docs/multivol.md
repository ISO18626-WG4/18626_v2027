# ISO 18626 Multi-volume and Multi-issue Loans (Draft)

**Target:** ISO 18626:2027  
**Status:** Working draft v0.4 for WG4 discussion, 28 December 2026  
**Branch:** `5--multivol`, based on `4--financials`; initial pull request targets `4--financials`, not `main`.   
**Dependencies:** Extensions, Conditional Negotiation Framework and Financial Tags.

SHALL, SHOULD and MAY describe requirements. 

## 1. Purpose and scope

A single resource-sharing loan may cover several individually enumerated units of a multi-volume title, serial or numbered series, including volumes, issues, numbers, parts and supplements. A supplying agency may not be able to provide all the requested units. Even when all agreed units can be supplied, items may travel in several packages or be dispatched and returned at different times.

This proposal enables:

- Explicit enumeration of bibliographic units in one request.
- Negotiation of a reduced scope of fulfillment within the existing supplier transaction.
- A structured association between the bibliographic units, physical item identifiers and packages.
- Partial dispatch and partial return while retaining one transaction lifecycle.
- Local item-level circulation and financial calculation, with financial transactions reported at the interagency transaction level.

The proposal is narrowly scoped to physical loans of enumerated volumes, issues, numbers, parts and supplements of the same bibliographic title, not multiple copies of a title, arbitrary collections of titles, bibliographic substitution or a general item-level circulation protocol. Ordinary single-item loans and copy requests retain their existing semantics.

## 2. Relationship to previous versions

ISO 18626:2017 permits one `volume` and one `issue` in BibliographicInfo. Its MultipleItemRequest subtype and MultipleItemRequestId group separate requests; they are not a mechanism for managing multiple physical items within one transaction.  ISO 18626:2021 makes `volume` repeatable, and allows multiple item identifiers and tracking identifiers. CILLT Use Case 21 describes enumerating volumes and communicating barcodes in corresponding order; Guidelines 7–8 describe retry-based handling of partial availability. However, the schema does not explicitly associate each barcode with a volume/issue or a shipment.

Existing `volume`, `issue`, flat `itemId`, and flat `trackingId` syntax remains available where applicable. MultipleItemRequest retains its existing purpose - multiple requests of the same title to different suppliers. This proposal adds structured associations instead of changing the meaning of existing elements.

## 3. Enumerating the requested scope

The existing repeatable `volume` element remains sufficient for a straightforward multi-volume title:

```xml
<bibliographicInfo xmlns="http://illtransactions.org/2013/iso18626">
    <title>Illustrative History of Modern Design</title>
    <volume>1</volume>
    <volume>2</volume>
    <volume>3</volume>
    <volume>4</volume>
</bibliographicInfo>
```

For multi-issue loans and other structured enumerations, use a `requestedItems` container. Each `requestedItem` identifies one bibliographic unit using the shared enumeration structure.

```xml
<bibliographicInfo xmlns="http://illtransactions.org/2013/iso18626">
    <title>Illustrative Journal of Design</title>
    <requestedItems>
        <requestedItem>
            <volume>12</volume>
            <issue>2</issue>
        </requestedItem>
        <requestedItem>
            <volume>12</volume>
            <issue>3</issue>
        </requestedItem>
        <requestedItem>
            <volume>13</volume>
            <issue>4</issue>
        </requestedItem>
    </requestedItems>
</bibliographicInfo>
```

The same shared enumeration structure SHALL be used for requestedItem, availableItem and each bibliographicUnit within itemInfo:

| Element | Occurrence | Example |
|---|---|---|
| volume | Optional | 12 |
| issue | Optional | 3 |
| number | Optional | 45 |
| part | Optional | B |
| supplement | Optional | 2 |
| chronology | Optional | 2 |

At least one element SHALL be present. Each designation is a nonblank string, not an integer, permitting values such as IV, 3A and 45/46. Elements appear in the schema sequence shown; this is not a mandatory bibliographic hierarchy. Use the designations as represented by the resource. Issue and number may be equivalent in some publications but SHALL NOT be automatically treated as interchangeable or inferred from one another. Enumeration elements represent the semantic meaning of bibliographic designations, independent of the language or abbreviation used by the publisher. Existing flat volume and issue fields remain unchanged; number, part and supplement are introduced only within the structured enumeration.

For example:

```xml
<requestedItems xmlns="http://illtransactions.org/2013/iso18626">
    <requestedItem>
        <number>45</number>
        <part>B</part>
    </requestedItem>
    <requestedItem>
        <number>46</number>
        <supplement>2</supplement>
    </requestedItem>
</requestedItems>
```

The legacy flat volume/issue syntax and the new structured enumeration are mutually exclusive within BibliographicInfo. A flat list of distinct, individually enumerated volumes without issues still defines a precise request scope. The existing one-volume/one-issue form is unambiguous. Use the structured form for multiple issues, combinations of enumeration designations, or any use of number, part, or supplement; do not infer associations from independent lists. Existing unenumerated strings such as "All" or "1-4" remain syntactically valid legacy data but are not a machine-processable enumeration for subset negotiation under this proposal.

The unit of selection is the bibliographic unit identified by its enumeration, not its eventual barcode. Each requested unit SHALL be distinct within this scope. When the requester cannot enumerate the scope unambiguously, use the existing clarification or RetryPossible/retry workflow before undertaking structured subset negotiation.

### 3.1 Discovery, holdings and automation (informative)

Bibliographic identification and determination of item-level availability are separate operations. A Z39.50 search or other bibliographic lookup may identify a title without exposing the enumeration, holdings, or local item records necessary to locate every requested bibliographic unit. Holdings data may be incomplete, expressed in ranges, or not directly associated with individual physical items. Several enumerated units may also be bound together. A successful match to a bibliographic record therefore does not establish that the specific requested units are held, available for loan, or eligible for supply.

Implementations may use local holdings and item queries, circulation and lending policy checks, or staff review to resolve requestedItems and the legacy individually enumerated volume fields. The protocol does not prescribe the discovery interface or how the supplying agency performs these operations. Where automated resolution is inconclusive, staff review may be needed before committing to fulfillment or proposing a subset. Failure to locate a unit automatically is not, by itself, confirmation that the unit is unavailable; an unresolved result should not be treated as a definitive negative holdings or availability decision.

In particular, `availableItems` represents the supplier's proposed scope of fulfillment after it determines what it can supply, not the raw output of a bibliographic or holdings query. The structured enumeration enables interoperable messaging but does not guarantee automated matching by existing ILL systems, and implementations should provide a practical route for manual review when their discovery or holdings integrations cannot resolve individual units.

## 4. Negotiating partial availability

### 4.1 Definition

A supplier that cannot supply every explicitly requested unit MAY propose a reduced scope through the existing conditional negotiation framework. A supplier's proposal SHALL NOT add or substitute a unit outside the original request. A requesting agency may counterpropose a different subset of the original scope; the supplier remains responsible for determining whether it can fulfill that proposal. Subset negotiation SHALL take place before dependent fulfillment begins and cannot reopen an accepted condition set.

Add `availableItems` as a third category of negotiable terms inside `conditionInfo`, alongside `lendingConditions` and `financialConditions` (and the existing prepayment and extension mechanisms). It is an optional, nonempty enumeration of the **complete proposed scope**, not a list of unavailable items or an incremental change. A proposal may contain only availableItems. Each counterproposal is a new complete condition set; a counterproposal retaining a reduced scope SHALL restate that scope. Omission of availableItems proposes the original requested scope, not an inherited subset. Initial requests already state their requested scope, so an initial requester proposal SHALL NOT use availableItems merely to duplicate or contradict BibliographicInfo.

### 4.2 Example: supplier can supply volumes 1 and 4

The supplier sends a Supplying Agency Message with status `ConditionsPending`, the applicable existing reason for message, and:

```xml
<conditionInfo xmlns="http://illtransactions.org/2013/iso18626">
    <conditionSetId>TNS-ILL-10001-001</conditionSetId>
    <proposalExpiresAt>2027-01-05T17:00:00Z</proposalExpiresAt>
    <availableItems>
        <availableItem>
            <volume>1</volume>
        </availableItem>
        <availableItem>
            <volume>4</volume>
        </availableItem>
    </availableItems>
</conditionInfo>
```

The requester may accept, reject, or counterpropose under the existing negotiation rules. Acceptance uses the existing `AcceptConditions` action and **direct message-level `conditionSetId`**; the enumeration is not retransmitted. The supplier may then report WillSupply. No new decision, action or condition-response wrapper is introduced. The supplier may include financial or lending conditions in the same proposal, subject to the existing financial and conditional semantics; the recipient accepts or rejects the entire condition set.

1. **Original request** - The requesting system transmits the patron's input without modification, using the existing volume element.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626"
    xmlns:ill="http://illtransactions.org/2013/iso18626"
    ill:version="2027">
    <request>
        <header>
            <supplyingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnu</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </requestingAgencyId>
            <timestamp>2027-01-06T14:00:00Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
        </header>
        <bibliographicInfo>
            <title>History of Modern Design</title>
            <volume>1-4</volume>
        </bibliographicInfo>
        <serviceInfo>
            <serviceType>Loan</serviceType>
        </serviceInfo>
    </request>
</ISO18626Message>
```

2. **Supplier evaluates the request** - The supplying agency interprets the range through automated holdings matching or staff review.

It determines that volumes 1 and 4 can be supplied and proposes an explicitly enumerated fulfillment scope.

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
            <timestamp>2027-01-06T14:15:00Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <supplyingAgencyRequestId>NYU-ILL-20001</supplyingAgencyRequestId>
        </header>
        <messageInfo>
            <reasonForMessage>RequestResponse</reasonForMessage>
        </messageInfo>
        <statusInfo>
            <status>ConditionsPending</status>
            <lastChange>2027-01-06T14:15:00Z</lastChange>
        </statusInfo>
        <conditionInfo>
            <conditionSetId>NYU-ILL-20001-001</conditionSetId>
            <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
            <availableItems>
                <availableItem>
                    <volume>1</volume>
                </availableItem>
                <availableItem>
                    <volume>4</volume>
                </availableItem>
            </availableItems>
        </conditionInfo>
    </supplyingAgencyMessage>
</ISO18626Message>
```

3. **Requester reviews and accepts** - The requesting application does not necessarily need to understand the original range programmatically. It could present the proposal to a staff member or patron.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626"
    xmlns:ill="http://illtransactions.org/2013/iso18626"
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
            <timestamp>2027-01-06T14:30:00Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <supplyingAgencyRequestId>NYU-ILL-20001</supplyingAgencyRequestId>
        </header>
        <action>AcceptConditions</action>
        <conditionSetId>NYU-ILL-20001-001</conditionSetId>
    </requestingAgencyMessage>
</ISO18626Message>
```

4. **Supplying agency - WillSupply** - After valid acceptance, the supplier commits to fulfillment. It does not retransmit the accepted condition set or use ConditionsAccepted, which denotes the supplier's acceptance of a requester-originated proposal.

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
            <timestamp>2027-01-06T14:31:00Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <supplyingAgencyRequestId>NYU-ILL-20001</supplyingAgencyRequestId>
        </header>
        <messageInfo>
            <reasonForMessage>StatusChange</reasonForMessage>
        </messageInfo>
        <statusInfo>
            <status>WillSupply</status>
            <lastChange>2027-01-06T14:31:00Z</lastChange>
        </statusInfo>
    </supplyingAgencyMessage>
</ISO18626Message>
```

No new action, status, or confirmation type is introduced for scope negotiation. The supplier may include financial or lending terms in the same proposal; the recipient accepts or rejects the entire set of conditions.

The original request remains immutable. The effective scope of the transaction is the accepted subset; the other volumes are not outstanding obligations of this supplier. Acceptance alone does not constitute shipment, receipt, a financial assessment or settlement.

### 4.3 Sourcing remaining volumes

Where the remaining units can be reliably determined, the requesting application MAY create a separate request for volumes 2 and 3 and direct it to another prospective supplier. It SHALL assign a new, unique requestingAgencyRequestId and SHALL prevent unintended duplicate fulfillment of units already committed by another supplier. Existing local grouping and MultipleItemRequest conventions may be used where applicable, but no new grouping identifier is mandated. When the original request was free text and the remainder cannot be determined automatically, the requester must resolve it through staff review or clarification before creating any follow-on request. The protocol does not prescribe the patron-facing workflow.

| Record | Scope |
|---|---|
| Original request TNS-ILL-10001 | Literal volume designation 1-4 or individual enumeration of volumes 1, 2, 3 and 4 within a single request |
| Accepted agreement with supplier A | Volumes 1 and 4 |
| New request TNS-ILL-10002 to supplier B | Volumes 2, 3 |

For a request that does not require new agreement, the original requested scope governs. Where an unexpanded range is used, the parties must establish its meaning before asserting full fulfillment. Accepted availableItems establishes an explicit effective scope without modifying the original request. Accepted terms are retained locally; no agreedConditionSetId is introduced for subsequent fulfillment.

## 5. Physical items and shipment

### 5.1 Structured DeliveryInfo

Each newly dispatched physical item SHALL be represented by one itemInfo, identified by its supplier-assigned itemId (e.g. a barcode or another stable identifier unique within the supplier transaction). Within itemInfo, one or more bibliographicUnit elements SHALL identify the distinct agreed units fulfilled by that physical item, using the shared enumeration type. The physical item identifier is authoritative for dispatch, package membership, receipt and return; bibliographic units determine coverage of the agreed fulfillment scope.

Several agreed bibliographic units MAY be supplied in one physical item, including separately enumerated issues bound together. The supplier SHALL enumerate every agreed unit that the item fulfills and SHALL NOT report additional incidental contents as fulfilled units outside the effective scope. The fact that a bound volume also contains other issues or titles does not expand the agreement or require an inventory of the item's entire contents. Local cataloging and discovery of bound material are implementation concerns. This proposal continues to exclude arbitrary multi-title requests, multiple copies of one unit, units requiring more than one physical item, and replacement specimens.

Each agreed unit SHALL be associated with no more than one physical item within the transaction. Identifiers and bibliographic associations SHALL remain consistent throughout the transaction; a duplicate report does not constitute another item. A single physical item fulfills all of its reported agreed units together, and is circulated, packaged, received and returned as one object.

The proposed `itemInfo` structure is repeatable in DeliveryInfo, instead of the flat repeated itemId list. For the structured multi-volume workflow, use itemInfo. The two forms are mutually exclusive within an occurrence of DeliveryInfo.

```xml
<deliveryInfo xmlns="http://illtransactions.org/2013/iso18626">
    <dateSent>2027-01-06T12:00:00Z</dateSent>
    <itemInfo>
        <itemId>32950704407541</itemId>
        <bibliographicUnit>
            <volume>1</volume>
        </bibliographicUnit>
    </itemInfo>
    <itemInfo>
        <itemId>32950704407597</itemId>
        <bibliographicUnit>
            <volume>4</volume>
        </bibliographicUnit>
    </itemInfo>
</deliveryInfo>
```

For a request for volume 12, issues 2, 3 and 4, a supplier may dispatch a single physical volume containing issues 1–6. Only the three agreed issues are reported:

```xml
<deliveryInfo xmlns="http://illtransactions.org/2013/iso18626">
    <dateSent>2027-01-06T12:00:00Z</dateSent>
    <itemInfo>
        <itemId>32950704407541</itemId>
        <bibliographicUnit>
            <volume>12</volume>
            <issue>2</issue>
        </bibliographicUnit>
        <bibliographicUnit>
            <volume>12</volume>
            <issue>3</issue>
        </bibliographicUnit>
        <bibliographicUnit>
            <volume>12</volume>
            <issue>4</issue>
        </bibliographicUnit>
    </itemInfo>
</deliveryInfo>
```

All three units are fulfilled by the one dispatch, one physical item identifier, one receipt and one return. The unrequested issues are incidental contents, not additional obligations.

Where a physical item does not have an existing local identifier, the supplying agency MAY assign a transaction-specific item identifier. The method of assigning and physically associating the identifier with the item is outside the scope of this standard.

DeliveryInfo in a dispatch notification enumerates the items in that dispatch event, not the complete historical set of dispatched items. For distinct dispatch dates, send separate notifications, each with its applicable dateSent. The supplier and requester maintain cumulative knowledge from valid messages. Repeating an already reported item SHALL NOT cause a duplicate loan or charge.

### 5.2 Package composition

The existing ShippingInfo courier and tracking fields do not associate a package with individual items. Add repeatable packageInfo, retaining the existing flat courier/tracking form for ordinary transactions. Each structured package carries one or more item identifiers, optional courierName and optional trackingId values. An untracked package may still be described by its item membership; no new mandatory package identifier is introduced.

```xml
<shippingInfo xmlns="http://illtransactions.org/2013/iso18626">
    <packageInfo>
        <courierName>FedEx</courierName>
        <trackingId>PACKAGE-A</trackingId>
        <itemId>32950704407541</itemId>
    </packageInfo>
    <packageInfo>
        <courierName>FedEx</courierName>
        <trackingId>PACKAGE-B</trackingId>
        <itemId>32950704407597</itemId>
    </packageInfo>
</shippingInfo>
```

Where the supplier describes package composition, each shipped item SHALL belong to exactly one package within the corresponding dispatch event, and each item reference within packageInfo SHALL identify an item in the corresponding DeliveryInfo. Multiple packages may be dispatched together or in successive events. A single package MAY contain physical items associated with multiple resource-sharing transactions. In such cases, the same courier and tracking identifier MAY be reported in multiple transactions. Each transaction SHALL enumerate only those physical items associated with that transaction. Tracking identifiers SHALL NOT be assumed to be unique across transactions. The flat and structured courier/tracking forms SHALL NOT be combined within the same ShippingInfo. Existing insurance and other transaction-level fields retain their meanings. Package descriptions do not constitute independent transactions or financial accounts.

## 6. Partial dispatch and partial return

Two additional states have been added to aid multi-vol shipment and receipt:

| Status | Semantics |
|---|---|
| `PartiallyLoaned` | At least one agreed bibliographic unit has been fulfilled through dispatch of a physical item, but the cumulative dispatches do not yet cover all agreed units. |
| `PartiallyReturned` | Cumulative dispatches cover all agreed bibliographic units and one or more, but not all, distinct dispatched physical items have been received back by the supplier. |

A PartiallyReceived status is not required. The requesting agency communicates receipt of individual physical items using the existing `Received` action and identifies the items received through itemRefs. Multiple Received messages MAY be used to report receipt of physical items at different times. Partial receipt does not itself alter the supplier's reported transaction status.

The supplier is authoritative for these aggregate states. No PartiallyReceived, PartiallyOverdue, PartiallyRenewed, PartiallyRecalled, PartiallyLost or PartiallyDamaged state has been introduced. Damage to any physical item supplied under the transaction SHALL be handled using the existing transaction-level damage mechanisms, irrespective of the number of physical items supplied. This does not imply that all items have been damaged. There are no independent item lifecycle statuses. An item identifier is an event correlation key, not a new transaction identifier.

The supplier SHALL send PartiallyLoaned when dispatching a proper subset of the effective scope. Once the union of bibliographic units associated with all dispatched itemIds covers the effective scope, the normal status is Loaned, regardless of the number of physical items. If all are fulfilled at once, no intermediate status is necessary. A supplier cannot use partial loaning to change agreed scope or to avoid its remaining fulfillment obligations. A permanent inability to complete an already accepted agreement requires existing non-fulfillment/exception handling; precise error codes are reserved for the error revision. No renegotiation or new terminal status is introduced here.

### 6.1 Receipt and return events

The existing requester actions `Received` and `ShippedReturn` remain unchanged. Add optional message-level itemRefs (a nonempty list of supplier-assigned itemId values) on the Requesting Agency Message. In structured multi-volume processing, these event messages SHALL identify the items actually received or shipped back. This does not create a partial-received transaction status. A ShippedReturn message MAY carry ShippingInfo with packageInfo describing return packages; when supplied, its item membership SHALL match the itemRefs of that event. `ShippedReturn` remains a shipment notice rather than confirmation of supplier receipt.

```xml
<itemRefs xmlns="http://illtransactions.org/2013/iso18626">
    <itemId>32950704407541</itemId>
</itemRefs>
```

Add optional message-level returnedItems (a nonempty list of itemId values) to the Supplying Agency Message. In structured multi-volume processing, return-receipt notifications SHALL identify the items the supplier has newly received. The supplier reports `PartiallyReturned` as applicable and uses `LoanCompleted` when all obligations are completed under the existing rules.

```xml
<returnedItems xmlns="http://illtransactions.org/2013/iso18626">
    <itemId>32950704407541</itemId>
</returnedItems>
```

The values identify items previously loaned in the same supplier transaction. They are event deltas, not cumulative lists, and the system processes duplicate notices idempotently. An item must have been dispatched before it can be reported received or returned. A return receipt does not itself close a financial assessment.

### 6.2 Workflow examples

| Step | Sender | Action or status | Event data |
|---|---|---|---|
| 1 | Requester | Request | Volumes 1–4 |
| 2 | Supplier | ConditionsPending | AvailableItems: 1, 4 |
| 3 | Requester | AcceptConditions | Direct conditionSetId |
| 4 | Supplier | WillSupply | Agreement retained locally |
| 5 | Supplier | PartiallyLoaned | Volume 1, barcode A, package A |
| 6 | Requester | Received | Barcode A |
| 7 | Supplier | Loaned | Volume 4, barcode B, package B |
| 8 | Requester | Received | Barcode B |
| 9 | Requester | ShippedReturn | Barcode A; optional return package |
| 10 | Supplier | PartiallyReturned | ReturnedItems: barcode A |
| 11 | Requester | ShippedReturn | Barcode B; optional return package |
| 12 | Supplier | LoanCompleted | ReturnedItems: barcode B; normal completion rules met |

A different workflow can dispatch both agreed volumes on the same day in two packages and transition directly to Loaned. Return of both items together can transition directly to LoanCompleted. In the bound-volume example, dispatching the one item fulfills the entire three-issue request and merits Loaned; receiving that same item back completes its physical return obligation. No partial status is required merely because a physical item contains several units. `PartiallyLoaned`/`PartiallyReturned` are not compulsory intermediate states.

### 6.3 Overlapping dispatch and return (proposed interpretation for review)

When an early return is received while other agreed bibliographic units have not yet been fulfilled through dispatch, report returnedItems with the applicable existing or partial status. `PartiallyLoaned` retains precedence over `PartiallyReturned` while the dispatch scope remains incomplete. When dispatch completes, report `PartiallyReturned` if some items are already back, rather than artificially emitting Loaned first. Existing exceptional transaction statuses (e.g. Overdue, Recalled) retain their semantics and are not superseded solely by a partial dispatch or return. Completion remains subject to the existing closure and exceptional handling rules.

This rule provides deterministic aggregation without adding a cross-product of statuses.

## 7. Local item management and transaction finances

The local supplying and requesting systems may track each physical item, loan dates, due dates, renewals, damage, losses, fines, replacement and processing fees under their own policies. ISO 18626 does not standardize an independent circulation state machine for each item. The protocol retains transaction-level renewal, recall, overdue, lost, and damaged semantics, as well as transaction-level dates and financial reporting. Item identifiers in shipping/receipt data facilitate reconciliation; they do not establish item-level financial accounts.

For example, a supplier locally assesses $5 overdue, $80 replacement and $25 damage charges associated with different volumes. The resulting transaction-level financial events are communicated through the `financialInfo` framework or externally. The total is $110; the proposal does not require per-volume financial references, mandate assessment categories, or changes to the accounting, tax, invoice, payment, or settlement rules. Local per-item calculations may be retained in each system for audit and dispute resolution.
