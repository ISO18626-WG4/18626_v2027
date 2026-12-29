# Lost and damaged material

**ISO 18626:2027 — Working draft v0.6, 29 December 2026**

## 1 Scope

This section specifies the exchange of information between requesting agencies and supplying agencies in relation to the loss, damage and recovery of supplied physical material, including the assessment and resolution of associated financial obligations and the provision of replacement material.

The procedures specified in this section apply to both single-item loans and loans comprising multiple physical items under one transaction.

The exchange of loss, damage and recovery information SHALL be independent of the exchange of financial information. Agencies MAY resolve financial obligations outside this standard.

## 2 Actions, statuses and reasons for message

### 2.1 Action

The following values apply to the action element of the Requesting Agency Message.

| Value | Description |
|---|---|
| `Lost` | The requesting agency reports that one or more supplied physical items have been lost. |
| `Damaged` | The requesting agency reports that one or more supplied physical items have been damaged. |
| `Found` | The requesting agency reports that one or more supplied physical items previously reported or declared lost have been located. |
| `ClaimReturned` | The requesting agency asserts that one or more supplied physical items have previously been returned, but receipt has not been confirmed by the supplying agency. |

### 2.2 Status

The following status values apply to the Supplying Agency Message in the circumstances specified in this section.

| Value | Description |
|---|---|
| `DeclaredLost` | The supplying agency has formally declared one or more supplied physical items lost. This status does not discharge the obligation to return outstanding material, establish financial responsibility or indicate financial settlement. |
| `CompletedWithoutReturn` | The transaction has been completed without requiring further return of original material. Outstanding financial obligations MAY remain. |

Other applicable fulfillment statuses, including `Loaned`, `Overdue`, `PartiallyLoaned`, `PartiallyReturned`, `Recalled` and `LoanCompleted`, retain their specified meanings.

### 2.3 ReasonForMessage

The following values apply to the reasonForMessage element of the Supplying Agency Message.

| Value | Description |
|---|---|
| `StatusChange` | The supplying agency communicates a change in fulfillment status, including a declaration of loss. |
| `Notification` | The supplying agency communicates information independently of, or in association with, the fulfillment status, in accordance with the applicable message rules. |
| `Found` | The supplying agency reports that one or more supplied physical items previously reported or declared lost have been located. |

A Supplying Agency Message with reasonForMessage `Found` MAY communicate a change in fulfillment status or retain the existing fulfillment status. The use of `Found` does not require an additional message with reasonForMessage `StatusChange` to communicate the same status transition.

Where a recovery event does not change fulfillment status, the supplying agency SHALL retain the existing status and its associated lastChange value. Where a recovery event changes fulfillment status, the supplying agency SHALL communicate the resulting applicable status and the corresponding lastChange value.

## 3 Loss, damage and recovery

### 3.1 General

The supplying agency SHALL remain authoritative for the fulfillment status of the transaction. Actions communicated by the requesting agency SHALL NOT of themselves determine that status.

The reporting of an incident, the declaration of loss, the determination of financial responsibility, the assessment of charges, the release of return obligations and the settlement of financial obligations are separate events or determinations.

The agencies SHALL distinguish an acknowledgement of message processing from acceptance of any assertion, confirmation of receipt of physical material, agreement to a charge or confirmation of financial settlement.

### 3.2 Loss reported by the requesting agency

The requesting agency MAY report the loss of supplied material using the `Lost` action.

The supplying agency is not required to transition the transaction to `DeclaredLost` in response to a `Lost` action. It MAY proceed directly to assessment of charges, communication of replacement requirements, or completion without return, as applicable.

Where the supplying agency requires the return of original material or the completion of other outstanding fulfillment obligations, the supplying agency SHALL retain an applicable nonterminal fulfillment status until those obligations have been resolved.

### 3.3 Loss declared by the supplying agency

The supplying agency MAY independently declare supplied material lost, including where material has not been returned following overdue notices, has been lost in transit, or is otherwise determined by the supplying agency to be lost.

When the supplying agency declares a loss, it SHALL communicate a Supplying Agency Message with reasonForMessage `StatusChange`, status `DeclaredLost` and the corresponding lastChange value.

The supplying agency MAY include information concerning the loss and, where applicable, financial assessments or replacement requirements.

A declaration of loss constitutes an administrative determination. It does not imply that the material is irretrievable. The declaration SHALL NOT of itself release the requesting agency from outstanding return obligations, establish financial responsibility or require the assessment of a charge.

### 3.4 Damage

The requesting agency MAY report damage to supplied material using the `Damaged` action. The supplying agency MAY communicate damage discovered by that agency using a Supplying Agency Message with reasonForMessage `Notification` or, where applicable, `StatusChange`.

The supplying agency MAY require the return of damaged material, authorize completion without return, assess applicable charges or specify replacement requirements. Reporting damage SHALL NOT of itself release the obligation to return material.

Damage information SHALL NOT be interpreted as an assessment of financial responsibility. Any assessment of charges SHALL be communicated in accordance with section 5.

### 3.5 Recovery of material

#### 3.5.1 Recovery by the requesting agency

When the requesting agency locates material previously reported or declared lost, it MAY communicate a Requesting Agency Message with action `Found`.

The `Found` action SHALL NOT be interpreted as a declaration that material has been dispatched or received by the supplying agency. Where the material is dispatched immediately upon recovery, the requesting agency MAY communicate the existing `ShippedReturn` action without first communicating `Found`.

If the material remains subject to a return obligation, recovery SHALL NOT discharge that obligation.

#### 3.5.2 Recovery by the supplying agency

When the supplying agency communicates that material previously reported or declared lost has been located by that agency, it SHALL use reasonForMessage `Found` in the Supplying Agency Message.

The supplying agency SHALL communicate the applicable fulfillment status in statusInfo. If all original material required to be returned has been received and the ordinary requirements for loan completion have been met, the supplying agency MAY communicate status `LoanCompleted`. Where obligations remain outstanding, the supplying agency SHALL communicate the applicable nonterminal status.

Where recovery includes confirmation of receipt of previously loaned material, the supplying agency SHALL report the return in accordance with the applicable receipt and item-correlation requirements. Finding an item SHALL NOT be interpreted as receipt of that item unless receipt is confirmed by the supplying agency.

Neither a separate supplier status `Found` nor a status `DeclaredFound` is defined.

#### 3.5.3 Consequences of recovery

Where previously lost material is recovered after charges have been assessed, the supplying agency MAY retain, reduce or waive those charges.
- Where a charge is reduced, the supplying agency SHALL communicate the revised amount using the `adjustments` element within `financialInfo`, identifying the affected line item or invoice.
- Where a charge is partially waived, the supplying agency SHALL communicate `PartiallyWaived` as the applicable `chargeStatus` or `invoiceStatus`.
- Where a charge is fully waived, the supplying agency SHALL communicate `Waived` as the applicable `chargeStatus` or `invoiceStatus`.
- Where a previously received payment is refunded, the supplying agency SHALL communicate the refund using `paymentInfo`, with `paymentStatus` set to `PartiallyRefunded` or `Refunded`, as applicable.
- Where other financial obligations remain outstanding, those obligations SHALL retain their applicable financial status.

Recovery of material SHALL NOT automatically remove previously assessed charges or result in financial settlement.

Recovery of material after closure of fulfillment SHALL NOT of itself reopen the fulfillment lifecycle or create a new resource-sharing transaction.

### 3.6 Claim of prior return

The requesting agency MAY communicate action `ClaimReturned` where it asserts that material has previously been returned but receipt has not been confirmed by the supplying agency.

The request MAY be made in response to a supplier declaration of loss, an overdue notice, or another circumstance in which expected return receipt has not been confirmed.

The requesting agency MAY provide a note and information identifying the original return shipment, including, where available, its dispatch date, courier or tracking identifier. Such information SHALL refer to the prior shipment and SHALL NOT be interpreted as a new dispatch event.

The supplying agency MAY retain its current fulfillment status while investigating the claim. The `ClaimReturned` action SHALL NOT constitute confirmation of receipt or compel the supplying agency to withdraw a declaration of loss.

If the supplying agency subsequently locates material previously reported or declared lost, it SHALL communicate the recovery in accordance with 3.5.2. If it confirms receipt of material without a recovery event, it SHALL communicate the receipt and applicable fulfillment status in accordance with the ordinary return workflow.

If the claim cannot be substantiated, the supplying agency MAY communicate the result of its investigation using reasonForMessage `Notification`, retaining or updating the fulfillment status as appropriate.

Where an associated financial assessment is disputed, the agencies MAY communicate the dispute using the applicable financial information procedures. The `ClaimReturned` action SHALL NOT itself establish a financial dispute, reverse an assessed charge or discharge an obligation.

## 4 Fulfillment status and loans of multiple physical items

### 4.1 Closure and reinstatement

The supplying agency MAY communicate `CompletedWithoutReturn` when it no longer requires the return of outstanding original material and all other fulfillment obligations have been resolved.

The supplying agency MAY communicate `CompletedWithoutReturn` without previously communicating `DeclaredLost`, including following a requester-reported loss.

Where material declared lost is recovered and the loan remains active, the supplying agency MAY communicate the applicable fulfillment status. Where all ordinary loan-completion requirements have been met, the supplying agency MAY communicate `LoanCompleted`.

The fulfillment status SHALL NOT be determined solely by the assessment, payment, waiver, write-off or settlement of a financial obligation.

The following table illustrates applicable status transitions. The table does not supersede other requirements governing status transitions.

| Previous status | Resulting status | Circumstance |
|---|---|---|
| `Loaned`, `Overdue`, `Recalled`, `PartiallyLoaned` or `PartiallyReturned` | `DeclaredLost` | The supplying agency declares a dispatched physical item lost. |
| `DeclaredLost` | `DeclaredLost` | An unresolved declaration remains applicable; for example, while investigating a claim of return or receiving other physical items. |
| `DeclaredLost` | Applicable nonterminal status | The declaration has been resolved, but fulfillment or return obligations remain. |
| `DeclaredLost` | `LoanCompleted` | Original material has been received and all ordinary loan-completion requirements have been met. |
| `DeclaredLost` or applicable nonterminal status | `CompletedWithoutReturn` | Outstanding return obligations have been released and all other fulfillment obligations have been resolved. |

### 4.2 Multiple physical items in a single request

The status `DeclaredLost` SHALL apply to the transaction as a whole. A declaration of loss relating to one or more physical items SHALL NOT imply that all physical items supplied under the transaction have been lost.

No separate item-level lifecycle statuses, `PartiallyLost` or `PartiallyDamaged` are defined.

For structured transactions comprising multiple physical items, the agency communicating loss, damage, recovery or a claim of prior return SHALL identify the affected physical items using the supplier-assigned physical item identifiers. These identifiers SHALL correspond to material previously dispatched under the same transaction. A physical item identifier SHALL NOT be interpreted as a separate transaction identifier.

Identification of an affected physical item SHALL NOT establish the scope or amount of the associated replacement obligation. Where a lost or damaged volume is part of a set that cannot be replaced by acquiring the individual volume, the supplying agency MAY identify the complete set as the required replacement and assess the applicable replacement cost, subject to the obligations and agreements between the agencies. The cost SHALL NOT be inferred by allocating a proportional share of the set's value to the affected volume. Identification of the set as the replacement requirement SHALL NOT change the identifiers of the original affected items or release other original material from its return obligation.

Where a physical item contains multiple bibliographic units, those units SHALL NOT be treated as separate physical items in the reporting of an incident. A supplier-assigned identifier MAY be used where a barcode is not available.

The supplying agency MAY continue to communicate the receipt of other physical items while an unresolved declaration of loss remains applicable. Such receipt SHALL NOT by itself extinguish the declaration or remaining return obligations.

While one or more loss declarations remain unresolved, `DeclaredLost` MAY be retained as the aggregate status, and newly returned items SHALL be reported through the applicable return-event structure.

The supplying agency SHALL NOT communicate terminal fulfillment status solely because an affected item has been declared lost, its charges have been settled, or other physical items have been returned. All remaining fulfillment obligations SHALL be resolved before terminal completion.

### 4.3 Preservation of event history

Implementations SHOULD distinguish requester-reported losses, supplier declarations, recovery events by either agency, claims of prior return, confirmed receipt and fulfillment closure in their recorded history.

Subsequent status transitions SHOULD NOT obscure earlier loss or recovery events. Repeated communication of the same event SHALL NOT be interpreted as additional incidents or returns.

## 5 Financial resolution and replacement material

### 5.1 General

The reporting of loss or damage, declaration of loss, recovery of material, claim of prior return and communication of replacement requirements MAY occur without the exchange of financial information.

Assessment and financial resolution SHALL be communicated in accordance with the financial information provisions, where those provisions are used.

The declaration of loss or reporting of damage SHALL NOT in itself authorize the assessment of charges. Assessments SHALL accord with the applicable obligations and agreements between agencies.

Conditional negotiation of fulfillment terms is not required merely to communicate a loss, damage, post-fulfillment assessment or replacement requirement.

### 5.2 Financial assessments and adjustments

The supplying agency MAY communicate assessments arising from loss or damage using financialInfo. Such assessments MAY include replacement, repair or other applicable charges.

Where an assessed amount is revised, the supplying agency SHALL communicate an `adjustment` within `financialInfo/adjustments`, with a distinct `adjustmentId`, the applicable `appliesToLineItemId` or `appliesToInvoiceId`, and the `revisedAmount`. A partial or full monetary waiver SHALL be communicated using `PartiallyWaived` or `Waived` as the applicable `chargeStatus` or `invoiceStatus`, together with the revised amount where required. Where funds previously received are returned, the supplying agency SHALL communicate the refund using `paymentInfo` with `paymentStatus` of `PartiallyRefunded` or `Refunded`, as applicable. A waiver is not a refund.

Recovery of original material, completion of fulfillment or receipt of replacement material SHALL NOT automatically constitute payment or settlement.

### 5.3 Replacement material

Replacement requirements, the provision of replacement material and the acceptance of replacement material SHALL be communicated using `replacementInfo` as specified in section 7, where the agencies exchange replacement information under this standard.

A replacement MAY comprise an individual copy, a volume, or a complete set. The scope of the required replacement SHALL be determined independently of the number of affected physical items and SHALL be communicated by the supplying agency. Acceptance of replacement material SHALL NOT constitute payment or automatically discharge unrelated financial obligations.

### 5.4 Independence of financial and fulfillment closure

A terminal fulfillment status MAY be communicated while associated financial obligations remain outstanding. Settlement, waiver, write-off or closure of financial obligations SHALL be communicated independently of fulfillment status in accordance with the applicable financial information provisions.

Where financial resolution is managed outside this standard, the agencies need not exchange detailed financial information in order to complete fulfillment.

## 6 Incident information

Loss and damage information MAY be communicated in the appropriate agency message. Such information MAY identify the affected physical items, the date and reason for the incident, its nature, and explanatory notes.

Where an incident date is communicated, it SHALL refer to the reported occurrence of the incident or the identified date of discovery, as applicable. It SHALL NOT be interpreted as the date of a supplier status transition unless those dates coincide.

The communication of loss or damage information SHALL NOT in itself determine responsibility for the incident or establish a financial obligation.

Where identification of affected items is required under 4.2, the incident information or applicable message-level item references SHALL identify those items.

## 7 Replacement information

### 7.1 General

The requesting agency and the supplying agency MAY exchange replacement information within the Requesting Agency Message and the Supplying Agency Message using `replacementInfo`.

The requesting agency SHALL use action `Notification` when communicating replacement information independently of another requesting agency action. The supplying agency SHALL use reasonForMessage `Notification` when communicating replacement information independently of a fulfillment status change, and MAY include replacement information with a message communicating another applicable event or status change.

The replacement status is distinct from the fulfillment status and financial status of the resource-sharing transaction. The agencies MAY communicate replacement information after the supplying agency has communicated `LoanCompleted` or `CompletedWithoutReturn`. A replacement message SHALL NOT by itself reopen the original loan, initiate a new loan, or change the lastChange value of an unchanged fulfillment status.

The provision of a replacement SHALL relate to the original transaction. A replacement SHALL NOT be reported as a return of the original supplied physical item.

### 7.2 ReplacementInfo elements

The following elements specify the proposed structure of `replacementInfo`. One or more replacementInfo occurrences MAY be included in an agency message when reporting independently identified replacement arrangements. The omission of an optional element in a subsequent report SHALL NOT withdraw previously communicated information.

| Element | Occurrence | Description |
|---|---|---|
| `replacementId` | Mandatory | Identifier of the replacement arrangement within the resource-sharing transaction. |
| `replacementStatus` | Mandatory | Current reported replacement event or status, as specified in 7.3. |
| `itemRefs` | Optional; required for affected items in structured multi-item transactions | Identifies original physical items for which the replacement arrangement is established. |
| `appliesToLineItemId` | Optional, repeatable | Identifies existing financial line items to which the replacement arrangement relates. |
| `bibliographicItemId` | Optional, repeatable | Identifies the required, proposed, purchased or delivered replacement material, as applicable to the replacementStatus. |
| `replacementItemUrl` | Optional | URL identifying a suitable, proposed or purchased replacement copy or set. |
| `replacementDueDate` | Optional | Date by which the supplying agency requires receipt of replacement material. |
| `replacementDeliveryAddress` | Optional | Physical destination specified by the supplying agency for delivery of replacement material. |
| `purchaseDate` | Optional | Date on which replacement material was purchased. |
| `purchaseReference` | Optional | Reference identifying the purchase or order. |
| `shippingInfo` | Optional | Courier and tracking information for the replacement shipment. |
| `note` | Optional | Supplementary requirements or information, including the required extent of a replacement set. |

The agency initiating a replacement arrangement SHALL assign a replacementId unique within the transaction. Subsequent communications relating to the same arrangement SHALL use that identifier. The identifier SHALL NOT identify a separate resource-sharing or financial transaction. Where more than one independent replacement arrangement exists, each SHALL have a distinct identifier.

The `itemRefs` element SHALL identify the original affected physical items, not newly acquired replacement material. Bibliographic identifiers and replacement requirements for a complete set MAY be communicated even where only one original physical item was affected. For example, a supplier MAY identify a lost volume through itemRefs and require a complete replacement set in the note and bibliographicItemId elements. The scope of the required replacement SHALL be unambiguous.

Where financial line item references are provided, they SHALL identify existing line items within the same transaction. A reference SHALL NOT of itself revise, waive or settle the line item.

### 7.3 ReplacementStatus

The following values apply to replacementStatus.

| Value | Communicating agency | Description |
|---|---|---|
| `Requested` | Supplying | The supplying agency communicates requirements for replacement material. |
| `Proposed` | Requesting | The requesting agency identifies prospective replacement material for the supplying agency's consideration. |
| `Approved` | Supplying | The supplying agency approves the proposed replacement material. Approval does not constitute receipt or acceptance of delivered material. |
| `Purchased` | Requesting | The requesting agency reports that replacement material has been purchased. Purchase does not constitute dispatch, receipt, acceptance or financial settlement. |
| `Shipped` | Requesting | The requesting agency reports that replacement material has been dispatched to the specified destination, including dispatch by a third party. |
| `Received` | Supplying | The supplying agency confirms receipt of replacement material; acceptance has not necessarily occurred. |
| `Accepted` | Supplying | The supplying agency confirms that the material received satisfies the replacement requirements of the identified arrangement. |
| `Rejected` | Supplying | The supplying agency determines that proposed or delivered replacement material does not satisfy the requirements of the identified arrangement. |

The supplying agency SHALL determine the acceptability of proposed and delivered replacement material. The requesting agency MAY report purchase or shipment of replacement material where the supplying agency has specified suitable material or otherwise authorized the replacement, in accordance with the applicable requirements.

An agency is not required to communicate every intermediate replacement status. For example, the requesting agency MAY proceed directly to `Purchased` where the supplier has identified an acceptable replacement copy. The supplying agency MAY communicate `Accepted` upon receipt and evaluation without first communicating `Received`. Where an independently reported event is repeated, the receiving agency SHALL NOT interpret the repeated report as a new purchase, dispatch, receipt or financial settlement.

### 7.4 Replacement requirements and approval

The supplying agency MAY specify the bibliographic description, acceptable identifiers, edition, extent, condition, replacement due date or other requirements for replacement material. The supplying agency MAY provide a URL identifying a suitable copy or set for purchase by the requesting agency.

Where a single lost or damaged volume forms part of a set, the supplying agency MAY require replacement of the complete set where applicable under the obligations and agreements between the agencies. The required replacement SHALL be described independently of the identification of the original affected physical item. Neither the loss of a single volume nor a replacement covering multiple volumes SHALL imply a particular charge or allocation of costs.

Where the requesting agency proposes replacement material for approval, it MAY identify that material by bibliographicItemId, replacementItemUrl or note. The supplying agency MAY communicate approval using `Approved` or communicate rejection using `Rejected`. Approval of replacement material SHALL NOT be treated as acceptance of a delivered replacement or as conditional negotiation of the original fulfillment terms.

### 7.5 Purchase and dispatch

Where the requesting agency communicates purchase of replacement material, it SHALL use replacementStatus `Purchased`. The requesting agency MAY include a purchaseDate and purchaseReference. Purchase information MAY be communicated before shipment or tracking information is available.

A replacement purchase SHALL NOT be reported as payment to the supplying agency for an assessed charge. It SHALL NOT of itself remove or reduce an assessed financial obligation.

Replacement material MAY be dispatched directly to the supplying agency by a third-party seller, or through the requesting agency. The material SHALL be delivered in accordance with the destination and instructions specified by the supplying agency. The requesting agency MAY communicate known shipment information using replacementStatus `Shipped` and the nested shippingInfo.

ShippingInfo within replacementInfo SHALL refer to the replacement shipment, not the original loan dispatch or original-material return. Where courier and tracking identifiers are communicated, they SHALL identify that shipment. Package references to original affected items SHALL NOT be used to identify newly acquired replacement material. No new `ShippedReturn` action SHALL be inferred from a replacement shipment.

### 7.6 Receipt, acceptance and rejection

The supplying agency MAY communicate receipt of replacement material using replacementStatus `Received`. Receipt does not constitute acceptance.

Where the supplying agency determines that the received material satisfies the requirements of the identified replacement arrangement, it SHALL communicate `Accepted` if reporting the resolution of that arrangement. Where the proposed or delivered material does not satisfy the requirements, the supplying agency MAY communicate `Rejected` with the reason in a note.

The supplying agency MAY accept a replacement consisting of a complete set where a single original volume was lost or damaged. Acceptance of an arrangement SHALL indicate that its replacement requirements have been satisfied; it SHALL NOT imply that the remaining original physical items have been returned or that unrelated obligations have been discharged.

The supplying agency MAY communicate an applicable adjustment following acceptance, including a reduction or waiver of charges associated with the replacement arrangement. Such a reduction SHALL be communicated using the referenced lineItemId or invoiceId in the appropriate financial adjustment, and the resulting revisedAmount. Where a charge is entirely waived, the supplying agency SHALL communicate `Waived` as its applicable chargeStatus or invoiceStatus; where a charge is partially waived, it SHALL communicate `PartiallyWaived`. Outstanding processing, service, repair and other charges MAY remain payable. Acceptance SHALL NOT be interpreted as a payment or refund.

If financial information is not exchanged under this standard, an agency MAY communicate `Accepted` without communicating associated financial adjustments.

---

## Annex A (informative) — Examples

The following examples show selected business messages. Protocol confirmation messages are omitted for clarity.

### A.1 Supplier-initiated loss declaration and recovery by the requester

| Step | Agency | Communication |
|---|---|---|
| 1 | Supplying | Status `Loaned` |
| 2 | Supplying | Status `Overdue` |
| 3 | Supplying | ReasonForMessage `StatusChange`; status `DeclaredLost`; optional loss details and assessments |
| 4 | Requesting | Action `Found`; original material located, pending return |
| 5 | Requesting | Action `ShippedReturn` |
| 6 | Supplying | Status `LoanCompleted` upon receipt and fulfillment completion |
| 7 | Supplying | Applicable financial adjustments, waivers or refunds |

If the requesting agency dispatches the material immediately on recovery, step 4 may be omitted.

### A.2 Requester-reported loss and replacement

| Step | Agency | Communication |
|---|---|---|
| 1 | Requesting | Action `Lost` |
| 2 | Supplying | ReasonForMessage `Notification`; assesses USD 125 replacement and USD 25 processing charges |
| 3 | Supplying | Communicates replacement requirements and optionally a URL identifying a suitable copy |
| 4 | Supplying | Status `CompletedWithoutReturn` when no other fulfillment obligations remain |
| 5 | Requesting | Action `Notification`; replacementInfo with `Purchased`, then `Shipped` if shipment information is available |
| 6 | Supplying | ReasonForMessage `Notification`; replacementInfo with `Received` or directly `Accepted` on evaluation |
| 7 | Supplying | Communicates financial adjustment to USD 0 and charge status `Waived`; USD 25 processing charge remains |
| 8 | Supplying | Reports financial status `Settled` following confirmed resolution of remaining obligations |

No intervening `DeclaredLost` status is required. Fulfillment is closed while financial obligations remain outstanding.

### A.3 Claim of return followed by recovery by the supplier

| Step | Agency | Communication |
|---|---|---|
| 1 | Requesting | Action `ShippedReturn`; original return shipment details |
| 2 | Supplying | ReasonForMessage `StatusChange`; status `DeclaredLost` |
| 3 | Requesting | Action `ClaimReturned`; identifies the original return shipment where available |
| 4 | Supplying | Investigates; retains status `DeclaredLost` |
| 5 | Supplying | Locates the original material; reasonForMessage `Found`; status `LoanCompleted` where completion requirements are met |
| 6 | Supplying | Applicable financial adjustments, waivers or refunds |

The relevant portion of the Supplying Agency Message at step 5 may be represented as follows (fragment, not a complete message):

```xml
<messageInfo xmlns="http://illtransactions.org/2013/iso18626">
    <reasonForMessage>Found</reasonForMessage>
</messageInfo>
<statusInfo xmlns="http://illtransactions.org/2013/iso18626">
    <status>LoanCompleted</status>
    <lastChange>2026-12-29T15:30:00Z</lastChange>
</statusInfo>
```

If the material cannot be located, the supplying agency may retain the status `DeclaredLost` and communicate the outcome of the investigation using `Notification`. The claim is not a new return dispatch.

### A.4 Loss of a volume within a multi-volume loan

Four distinct physical volumes are dispatched under one transaction. The supplying agency declares volume 2 lost, communicates `DeclaredLost` and identifies the affected physical item. Volumes 1, 3 and 4 remain returnable under the loan agreement.

| Step | Agency | Communication |
|---|---|---|
| 1 | Supplying | `DeclaredLost`; affected item: volume 2 |
| 2 | Requesting | `ShippedReturn`; item references for volumes 1, 3 and 4 |
| 3 | Supplying | `Notification`; retains `DeclaredLost`; returnedItems for volumes 1, 3 and 4 |
| 4 | Supplying | `CompletedWithoutReturn` after releasing the remaining original-material obligation, if applicable |

If volume 2 is recovered instead, either agency may report `Found` using its respective message mechanism; the supplier determines the applicable resulting aggregate status. Financial settlement remains independent.

### A.5 Purchase of a replacement by the requesting agency

The supplying agency has specified and approved replacement material and assigned replacementId REP-001. The requesting agency has purchased the replacement from a bookseller for direct delivery to the supplying agency. Tracking information is not yet available. The original item and applicable financial charge are identified independently of the purchased material.

```xml
<ISO18626Message
    xmlns="http://illtransactions.org/2013/iso18626"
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
            <timestamp>2026-12-29T15:30:00Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <supplyingAgencyRequestId>NYU-ILL-98765</supplyingAgencyRequestId>
        </header>
        <action>Notification</action>
        <replacementInfo>
            <replacementId>REP-001</replacementId>
            <replacementStatus>Purchased</replacementStatus>
            <itemRefs>
                <itemId>32101098765432</itemId>
            </itemRefs>
            <appliesToLineItemId>CHG-001</appliesToLineItemId>
            <purchaseDate>2026-12-29</purchaseDate>
            <purchaseReference>ORD-987654</purchaseReference>
            <note>Replacement purchased for direct delivery to the
                supplying agency. Tracking information is not yet available.</note>
        </replacementInfo>
    </requestingAgencyMessage>
</ISO18626Message>
```

No financialInfo is required for this purchase report. The purchase is not a payment to the supplying agency.

After receiving and accepting the replacement, the supplying agency may communicate the following message sections (fragments, not a complete message). The fulfillment status has already been `CompletedWithoutReturn` since 29 December and remains unchanged. The supplying agency waives the USD 125 replacement line item (CHG-001) and retains the USD 25 processing fee. For this example no invoice-level adjustment or payment is required.

```xml
<messageInfo xmlns="http://illtransactions.org/2013/iso18626">
    <reasonForMessage>Notification</reasonForMessage>
</messageInfo>
<statusInfo xmlns="http://illtransactions.org/2013/iso18626">
    <status>CompletedWithoutReturn</status>
    <lastChange>2026-12-29T14:00:00Z</lastChange>
</statusInfo>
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

### A.6 Replacement of a complete set

A supplier loans a four-volume work. The requester reports one volume lost. The supplier determines that the individual volume is not available separately and that a complete set must be acquired to replace it, in accordance with the obligations and agreements between the agencies.

The supplier identifies only the lost volume in the incident and replacement itemRefs. In its `Requested` replacementInfo, it specifies the complete four-volume set as the required replacement, using an appropriate bibliographic identifier, URL or note. An assessment, where applicable, represents the actual charge associated with replacing the required set, not one quarter of its cost. The original three remaining volumes are still subject to the applicable return obligations.

The requester reports purchase of the required set using `Purchased` under the same replacementId. The supplier communicates `Accepted` when the set is received and satisfies its replacement requirements. Acceptance may result in the corresponding financial adjustment; no other original-item return obligation or unrelated charge is automatically discharged.

---

## Annex B — Editorial and schema work remaining (draft only)

This annex is a working-group review aid and is not proposed normative standard text.

### B.1 Code list changes

| Code list | Additions relative to consolidated working XSD |
|---|---|
| Action | `Damaged`, `Found`, `ClaimReturned` |
| Status | `DeclaredLost` |
| ReasonForMessage | `Found` |
| ReplacementStatus (new list) | `Requested`, `Proposed`, `Approved`, `Purchased`, `Shipped`, `Received`, `Accepted`, `Rejected` |

`Lost`, `CompletedWithoutReturn`, `StatusChange`, `Notification` and the financial statuses already exist in the working baseline. No new `DeclaredFound`, supplier `Found`, `PartiallyLost` or `PartiallyDamaged` status is proposed. Whether a distinct supplier damage status is required remains open.

### B.2 Candidate incident structures

The following structures and field names remain under review; the normative requirements in section 6 do not yet prescribe their exact XML grammar.

| Structure | Occurrence | Purpose |
|---|---|---|
| `lostInfo` | Optional | Loss event information. |
| `damagedInfo` | Optional | Damage event information. |
| `itemRefs` | Optional; required for affected-item correlation in structured multi-item processing | Supplier-assigned item identifiers. |
| `lostDate` / `damageDate` | Optional | Incident date. |
| `lostReason` / `damageType` | Optional | Open code identifying incident reason or type. |
| `note` | Optional | Supplementary explanation. |

Candidate loss reasons: `OverdueNotReturned`, `LostByPatron`, `LostInTransit`, `LostAtRequestingAgency`, `LostAtSupplyingAgency`, `DeclaredLostAtCustoms`, `Other`.

The supplier-side `Found` reason requires affected-item correlation for structured multi-item transactions even when recovery does not establish return receipt. The existing supplier `returnedItems` SHALL NOT be repurposed to assert a return that did not occur. A supplier message-level itemRefs structure, or an equivalent incident reference, is a candidate solution. Exact placement, event identity, repeat-report semantics and code list definitions remain to be agreed.

### B.3 Replacement information

Section 7 specifies the proposed replacement elements and status meanings. The XSD must implement replacementInfo on both agency messages, establish the ordered grammar and cardinality, and add the new replacementStatus closed code list. Confirm identifier collision handling when either agency initiates an arrangement. Confirm whether cancellation, failed replacement, or return of rejected replacement material requires additional replacement codes. Review whether to use the existing physicalAddress type for replacementDeliveryAddress and limit nested replacement shippingInfo to the flat courier/tracking form until structured replacement-package identifiers are specified.

Example A.5 uses the existing agency message envelope and financial fields with the proposed replacementInfo structure. The ordering of new message-level structures is subject to schema review. The examples containing replacementInfo are not yet valid against the unmodified baseline XSD.
