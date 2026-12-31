Presentation: 

[SME Survey Data]( https://docs.google.com/presentation/d/1w2ocyiBFnd2E0IBF4OGKBmZe683vZOEGzaMmlPG-s74/edit?slide=id.p#slide=id.p)

[Proposals for FinancialInfo Section of ISO18626 Message Body](https://docs.google.com/presentation/d/1hl8P9XHPa0s5TLCYvFdy1JuwzExlwmMA3j4hM0YNsNU/edit?slide=id.g3d3e4b6e28e_0_20#slide=id.g3d3e4b6e28e_0_20)

[Example Use Cases](https://docs.google.com/document/d/1hMZxdM14J4zsCJ4zKpYMVIkabpGZu5LiZ3C7YwkpkAE/edit?tab=t.0)

# FinancialInfo Extension (Draft)

This document builds on the committee's financial scenarios, including no-charge supply, fee-based supply, cancellations, consortial billing, invoicing, prepayment, post-fulfillment payment, multiple charges, taxes and currency differences. SHALL, SHOULD and MAY identify proposed normative requirements.

## 1. Purpose and scope

Financial information supports the exchange of assessed charges, invoices, payments, reductions and financial resolution information between resource-sharing agencies. Its purpose is to enable interoperability between resource-sharing systems, not to replace accounting systems, execute payments, or prescribe financial accounting practices.

Financial information is an optional capability defined within the core ISO 18626 protocol. Implementations are not required to support financial information to conduct ordinary resource-sharing transactions. Implementations supporting this capability SHALL conform to the applicable syntax and processing requirements. An implementation that does not support financial information SHALL NOT silently disregard financial information where doing so could result in an unauthorized financial obligation or an incorrect transaction outcome.

Networks using reciprocal lending, fixed agreements or entirely external billing MAY conduct transactions without transmitting financial information. The absence of `financialInfo` does not establish that the service is free of charge or that costs have been paid. 

## 2. Definitions and actors

| Term | Meaning |
|---|---|
| Financial responsibility | Responsibility for the financial obligation associated with a resource-sharing transaction. |
| Maximum cost | The requesting agency's initial authorization for the total cost of fulfillment. |
| Financial condition | A proposed economic term requiring agreement, as defined by the conditional negotiation framework. |
| Assessed charge | A monetary obligation communicated by the supplying agency in accordance with applicable authorization or established terms. |
| Line item | An individually identifiable assessed charge within a financial transaction. |
| Invoice | A billing record that may relate to one or more charges and one or more resource-sharing transactions. |
| Payment | Funds or an applicable means of settlement reported in relation to an obligation. |
| Adjustment | A supplier-originated reduction to a previously assessed charge. |
| Financial closure | The end of financial tracking within the ISO 18626 transaction. This does not necessarily indicate payment. |

The supplying agency is authoritative for its assessed charges, invoices, adjustments, and settlement verification. The requesting agency may communicate payment information and references. The responsible paying agency may be a different institution, such as a central resource-sharing office, vendor or consortium. Identifying such an agency does not itself establish its consent or financial authority.

A broker MAY relay financial information but SHALL NOT originate a financial obligation, acceptance, adjustment or settlement assertion on behalf of another agency. A broker acting in its own capacity is distinct from a broker acting as an intermediary.

## 3. Core design principles

1. Financial information is a core capability, but `financialInfo` is optional within an individual transaction.  Failing to adopt this functionality may have further consequences, such as lost/damaged workflows.   
2. Existing ISO 18626 message types, actions and reasonsForMessage have been re-used (as opposed to creating new message structures specifically for financial topics).
3. Financial authorization, conditional negotiation and financial events are distinct.
4. Financial responsibility belongs to the requesting agency by default. Responsibility may be assigned to another appropriately identified agency, subject to applicable authorization.
5. Requesting and supplying agencies may maintain their own financial transaction identifiers.
6. Each assessed line item has a unique identifier within its financial transaction.
7. Currency is established at the financial transaction level, not independently for each line item. Every message carrying monetary amounts SHALL explicitly identify that currency.
8. The supplier reports assessed amounts. The requester is not required to reproduce the supplier's charge calculation.
9. Fulfillment status and financial status are independently determined. Financial tracking may conclude before or after loan fulfillment.
10. Financial closure does not necessarily signify payment. `ClosedExternally`, `Waived`, or `Adjusted` indicates that further financial tracking is outside the ISO 18626 transaction.
11. Invoices may cover multiple charges and resource-sharing transactions. Partial payments may be reported, but the protocol does not model installment plans.
12. Only the supplying agency may adjust its assessed charges, and adjustments SHALL NOT increase past the previously agreed-upon obligation.
13. Additional financial authorization, where required for fulfillment, SHALL be obtained using conditional negotiation. Accepted condition sets cannot be modified.
14. Agencies SHALL communicate the financial information relevant to the event being reported. Previously communicated information need not be retransmitted; omission does not delete or resolve the outstanding transaction.
15. The protocol exchanges financial information, links, and references, not payment credentials or accounting instructions.

---

## 4. Financial responsibility and identifiers

### 4.1 Financial responsibility

Use the existing `type_agencyId` structure, including the open agency identifier type and value, with ISIL supported when available. An agency identified through a vendor, regional or network directory may use an applicable governed identifier scheme. The identifier scheme and value together identify the responsible agency.

Illustrative element:

```xml
<financialResponsibility xmlns="http://illtransactions.org/2027/iso18626">
    <agencyIdType>ISIL</agencyIdType>
    <agencyIdValue>US-demo-req</agencyIdValue>
</financialResponsibility>
```

The same structure can carry an applicable OCLC identifier or another recognized scheme. Standardizing additional agency identifier code values remains part of code-list and directory reconciliation work. A directory identifier does not demonstrate authorization to incur a charge.

Where `financialResponsibility` is omitted and no different responsibility has previously been explicitly established for the financial transaction, the requesting agency identified by `requestingAgencyId` SHALL be the financially responsible agency. Where another agency assumes financial responsibility, that responsibility SHALL be established by applicable agreement or authorization and explicitly communicated through `financialResponsibility`. In subsequent incremental financial messages, omission of `financialResponsibility` SHALL NOT revoke or change a previously established assignment. Omission SHALL NOT be interpreted as assignment of responsibility to an intermediary.

### 4.2 Financial transaction identifiers

| Element | Purpose |
|---|---|
| `requestingAgencyFinancialTransactionId` | Identifies the financial transaction in the requesting agency's system. |
| `supplyingAgencyFinancialTransactionId` | Identifies the financial transaction in the supplying agency's system. |

These identifiers are independent of the existing resource-sharing request identifiers. Each is allocated by the corresponding agency and is optional until allocated. Once allocated, an identifier SHALL be preserved and reused for the same financial transaction whenever required for correlation. An identifier SHALL be interpreted in the context of the issuing agency and the associated resource-sharing transaction. The receiving party does not need to adopt the other agency's identifier as its local key.

A line-item identifier SHALL be unique within the relevant supplier financial transaction. Invoice and payment identifiers belong to their respective issuing systems and may span multiple resource-sharing transactions. Repeated notification of an existing identifier SHALL NOT create another charge, invoice or payment.

When a broker maps identifiers locally, the original issuer, identifier and correspondence SHALL be preserved.

---

## 5. Financial information structure

Add an optional, non-repeatable `financialInfo` structure to `request`, `requestingAgencyMessage` and `supplyingAgencyMessage`. Its proposed placement is after any conditional information and before message-level `extensions`. No new top-level message type. Confirmations acknowledge message processing, not payment or acceptance of a financial obligation.

The following table is a candidate for the XSD phase.

| Element | Occurrence | Semantics |
|---|---|---|
| `financialResponsibility` | Optional, non-repeatable. | Identified agency responsible for the obligation; defaults to the requesting agency when no other assignment has been established. |
| `requestingAgencyFinancialTransactionId` | Optional, non-repeatable. | Requester's financial transaction identifier. |
| `supplyingAgencyFinancialTransactionId` | Mandatory, non-repeatable.| Supplier's financial transaction identifier. |
| `currencyCode` | Optional, non-repeatable. Mandatory when monetary amounts are included. | Mandatory in every message containing monetary amounts; one currency per financial transaction. |
| `lineItems` | Optional, non-repeatable.| One or more identifiable assessed charges or line-item status updates relevant to the message. |
| `adjustments` | Optional, repeatable | Candidate structure for one or more individually identified downward adjustments to assessed line items; exact syntax subject to review. |
| `totalAmount` | Optional, non-repeatable. | Current aggregate assessed amount for this resource-sharing financial transaction, when reported. |
| `financialStatus` | Optional, non-repeatable. | Overall financial resolution status. |
| `invoiceInfo` | Optional, repeatable. | Invoice reference, associated charges and relevant invoice-level information. |
| `paymentInfo` | Optional, repeatable. | Payment reference and relevant payment information. |
| `extensions` | Optional, non-repeatable. | Governed supplementary data, appearing last. |

A message carrying financial information SHALL contain substantive information relevant to the event; an empty wrapper is not a financial event. Existing resource-sharing identifiers in the header establish context. Once known, relevant financial identifiers SHALL be included consistently when reporting an event that refers to them.

Every message containing monetary amounts in `financialInfo` SHALL include exactly one `currencyCode` in that structure, including subsequent assessments, adjustments, totals, invoice amounts, payment amounts and refunds. The currency SHALL match the established financial transaction currency. A message containing no monetary amounts MAY omit `currencyCode`; this omission does not change the established currency. A receiver SHALL NOT infer a missing currency for a monetary message. This conditional occurrence requirement SHALL be enforced by the application wherever the XSD cannot express it directly.

## 6. Line items, currency and taxes

### 6.1 Assessed amounts

A financial transaction has a single currency, represented by the existing open-code currency mechanism (ISO 4217). All line-item amounts and totals within that financial transaction use that currency. Every message carrying monetary values SHALL explicitly repeat the transaction-level `currencyCode`. Monetary values use decimal representation, without an added per-line currency attribute or element.

Each line item identifies its charge and cost category. An itemized assessment may be transmitted as follows:

```xml
<financialInfo xmlns="http://illtransactions.org/2027/iso18626">
    <supplyingAgencyFinancialTransactionId>SUP-FIN-001</supplyingAgencyFinancialTransactionId>
    <currencyCode>USD</currencyCode>
    <lineItems>
        <lineItem>
            <lineItemId>001</lineItemId>
            <costType>Service</costType>
            <monetaryValue>25.00</monetaryValue>
            <chargeStatus>Outstanding</chargeStatus>
        </lineItem>
        <lineItem>
            <lineItemId>002</lineItemId>
            <costType>Shipping</costType>
            <monetaryValue>10.00</monetaryValue>
            <chargeStatus>Outstanding</chargeStatus>
        </lineItem>
    </lineItems>
    <totalAmount>35.00</totalAmount>
    <financialStatus>Outstanding</financialStatus>
</financialInfo>
```

The amount is an assessment, not a proposed financial condition. It SHALL be consistent with the maximum authorization, accepted conditions or applicable established obligations. The requester is not required to reproduce the supplier's fee calculation. A repeated charge or completion notification SHALL NOT cause the charge to be assessed again.

Where `totalAmount` is supplied, it represents the aggregate assessment for the resource-sharing financial transaction after applicable reductions; it is not the sum of only those line items appearing in an incremental message, nor does it represent payment received or outstanding balance.

### 6.2 Maximum costs and conditional negotiation

Retain `billingInfo/maximumCosts` as the overall initial fulfillment cost authorization. Charges at or below that amount do not require conditional negotiation solely on the basis of cost. Where `maximumCosts` is omitted, established financial terms apply; in the absence of such terms, no fulfillment charges are authorized without explicit acceptance.

Where the supplier's proposed charges and the requesting agency's `maximumCosts` are expressed in different currencies, the supplying agency SHALL NOT determine authorization solely by comparing their numeric values. Where an established agreement between the participating agencies defines an applicable currency conversion mechanism, that mechanism MAY be used to determine whether the proposed charges fall within the authorized amount.

In the absence of such an agreement, the supplying agency SHALL communicate the proposed charges in its assessment currency through the conditional negotiation framework and obtain acceptance before proceeding with dependent fulfillment.

An accepted financial condition exceeding the maximum or expressed in a different currency authorizes the specific agreed charges, not unrelated charges or an unrestricted increase. `conditionInfo` communicates offered and agreed terms; `financialInfo` communicates assessments and their subsequent resolution. Acceptance itself is not a charge assessment or payment.

### 6.3 Cost type vocabulary

Cost categories use the open-code model. Existing standardized code values should be preserved where their meanings remain applicable. The following candidate vocabulary reconciles the committee examples with the conditional proposal; spellings and definitions of new codes remain subject to code-list review.

| Value | Meaning |
|---|---|
| `Service` | Charge for the resource-sharing service. |
| `BaseFee` | Fixed or minimum assessment for the service. |
| `CopyrightFee` | Copyright-related charge associated with supply. |
| `Shipping` | Transportation or delivery charge. |
| `Packaging` | Packaging charge. |
| `Insurance` | Insurance premium or charge; not the coverage amount. |
| `Tax` | Applicable tax charge. |
| `VAT` | Value-added tax, if separately identified; proposed code. |
| `PageOverageFee` | Assessment for pages exceeding an included allowance; proposed code. |

The existing `InsuranceCoverage` value expresses the amount of coverage required, not a premium or assessed charge, and must not be added to payable totals. It may occur as a financial condition. Use the existing `Service` cost type for service charges, including priority processing charges. The requested service level is communicated through the existing `serviceLevel` element, not through a separate cost type. The earlier `serviceFee` examples in `conditionals.md` SHALL be reconciled to `Service`; capitalization and mapping of the other proposed cost codes remain subject to code-list review before the XSD is finalized.

Tax and fee components may be reported separately. An amount already included in a charge SHALL NOT be counted again as a separate charge. The supplier communicates actual assessed amounts for taxes and variable charges, including page overage; the receiving agency is not required to apply tax rates, reconstruct discounts or derive the assessment. Additional calculation details, if required by an agreed network, may use extensions. Lost, damaged, repair and replacement charges are deferred.

### 6.4 Different local currencies

### 6.4 Different local currencies

The supplier's assessed currency governs the financial transaction, subject to the applicable financial authorization or established agreement between the participating agencies. Financial information communicated within that transaction SHALL use the established currency.

ISO 18626 does not prescribe currency conversion mechanisms, exchange-rate providers, conversion dates or rounding policies. These remain the responsibility of the participating agencies, their financial service providers or their established network agreements.

Where payments are made in a currency different from the transaction currency, the amount applied to the financial obligation SHALL be reported in the established transaction currency. A subsequent payment, invoice or adjustment SHALL NOT independently change the currency of the established obligation. An external settlement reference MAY identify the underlying conversion or accounting record.

An invoice covering charges from several financial transactions may have a separate aggregate accounting record outside the scope of a particular transaction. A cross-currency invoice does not require receiving systems to convert or aggregate amounts expressed in different currencies. The amounts attributable to each resource-sharing transaction remain expressed in its established currency.

Additional currency conversion and reconciliation information MAY be communicated through the extension framework where required.

## 7. Billing, invoices and payments

### 7.1 Billing arrangements, payment methods, financial responsibility and financial status

The protocol distinguishes four independent aspects of a financial obligation:

| Element | Semantics |
|---|---|
| `billingMethod` | The arrangement under which charges are billed and administered, such as invoice-based or account-based billing. |
| `paymentMethod` | The mechanism by which payment is made, such as a credit card, bank transfer, voucher or network payment service. |
| `financialResponsibility` | The agency responsible for the financial obligation, as defined in Section 4.1. |
| `financialStatus` | The state of resolution or external closure of the obligation within the protocol, as defined in Section 8. |

These concepts SHALL NOT be treated as interchangeable. The billing arrangement does not establish that payment has occurred, identify the agency responsible for the obligation, or determine the financial status.

#### Billing arrangements

Retain the existing scheme/value mechanism for `billingMethod` and introduce it as an optional, non-repeatable element of `financialInfo` to report the applicable billing arrangement. The existing `billingInfo` may communicate billing and payment preferences and the maximum cost authorization; `financialInfo` communicates the arrangement applicable to the financial transaction.

The following open-code values are proposed:

| Value | Semantics |
|---|---|
| `Invoice` | Charges are billed through an invoice issued to the financially responsible agency. |
| `Account` | Charges are recorded against an established institutional or interagency billing account. |
| `Direct` | Charges are settled directly without an invoice or established billing account. |

The billing arrangement provides context for financial administration and reconciliation, and may help the participating agencies determine where the financial system of record resides. It does not identify a particular accounting system or establish which system is authoritative. Such arrangements remain a matter for the participating agencies. Account-based billing may result in periodic invoices; reporting an invoice reference does not necessarily change the established billing arrangement.

#### Payment methods

Retain the existing scheme/value mechanism for `paymentMethod`. Where payment information is exchanged, the payment method identifies the mechanism used to settle the obligation, for example a credit card, a bank transfer, IFM, LAPS or an IFLA voucher, where applicable. An invoice or institutional billing account is not, in itself, a payment mechanism. The allocation of existing open-code values to billing and payment methods SHALL be reconciled during code-list review; the proposed distinctions do not require removal of supported legacy schemes without review.

An agency need not report a payment method when issuing or receiving an invoice if the method has not been determined or is not known to its resource-sharing system.

#### Financial responsibility

Where `financialResponsibility` is omitted and no different assignment has previously been established, the requesting agency SHALL be financially responsible. A billing arrangement or payment mechanism SHALL NOT override that responsibility. An alternative financially responsible agency may be identified subject to the authorization requirements in Section 4.1. The use of an external accounting system or a broker does not transfer responsibility by itself.

#### Financial status and external accounting

Financial status is independent of the billing arrangement, the method of payment and the fulfillment status. An institution may receive or issue an invoice while administering payment and reconciliation entirely through an external accounts payable, accounts receivable or other accounting system.

Where the participating agencies' financial arrangements permit tracking to conclude within the protocol, the applicable financial status may be reported as `ClosedExternally`. An invoice may remain outstanding in the external system after the resource-sharing transaction closes. `ClosedExternally` SHALL NOT be used as a billing method or payment method, and SHALL NOT be interpreted as evidence that an invoice has been paid, waived or written off, or that financial responsibility has been discharged.

For example, a supplier may issue an invoice for service, the requesting university may transfer that invoice to its central accounts payable system, and the parties may conclude protocol-level financial tracking under their established agreement. The billing method is `Invoice`, the financially responsible agency is the requesting agency unless otherwise established, and the financial status is `ClosedExternally`. The payment method may be omitted if it is unknown.

### 7.2 Invoices

An invoice may cover multiple line items, multiple resource-sharing transactions or both. An agency MAY identify eligible transactions through an external report or reconciliation process and associate the same invoice identifier with each applicable resource-sharing request. The existing request identifiers in the message header identify the request to which the invoice information applies. The protocol SHALL convey the invoice identifier and relevant charge references for that request; it need not transmit the complete invoice or a list of all other requests it covers.

Proposed invoice information:

| Element | Purpose |
|---|---|
| `invoiceId` | Identifier scoped to the invoice issuer. |
| `invoiceDate` | Date of issuance. |
| `invoiceDueDate` | Due date, where applicable. |
| `invoiceAmount` | Invoiced amount attributable to the resource-sharing transaction, when communicated; establishes the baseline for an invoice-level adjustment. |
| `appliesToLineItemId` | Repeatable references to charges associated with this transaction. |
| `invoiceStatus` | Status of the referenced invoice. |

An invoice's aggregate amount or overall payment status SHALL NOT be treated automatically as the amount owed or settled by each individual resource-sharing transaction. Where an invoice spans several transactions, reconciliation SHALL preserve the amount and relevant references attributable to each transaction. The same invoice reference may appear in more than one resource-sharing transaction; that does not indicate multiple invoices. A local or external reconciliation process MAY update multiple transactions in a batch, including their invoice association and financial status as appropriate. A supplier may perform the same function, transaction by transaction. Any resulting ISO 18626 notification remains scoped to the request identified in its header. Receipt of invoice information for one request SHALL NOT by itself change or close other requests referencing the same invoice.

An institution may issue an invoice and track its payment entirely in an external system. It may report `ClosedExternally` once the applicable financial tracking obligations have been handed off. Doing so is not a declaration of payment.

### 7.3 Payments and proof

Payments are performed through the applicable financial service outside the ISO 18626 protocol. The protocol may exchange relevant payment information, payment status, references and proof-of-payment information. A requester's assertion that payment has been initiated or completed is distinct from the supplier's verification and application of the payment to an obligation.

Proposed payment information includes `paymentReference`, `paymentMethod`, `paymentStatus`, `paymentDate`, `paymentAmount`, relevant invoice or charge references and optional `proofOfPayment`. The amount reported for a resource-sharing financial transaction is the amount attributable to it in its established currency. External payment identifiers need not be replaced by ILL transaction identifiers.

Proof-of-payment information SHOULD use an authoritative reference, for example, a voucher, accounting system, clearing-service or payment-service reference. ISO 18626 messages shall not require full payment-card numbers, security codes, bank credentials, or other secrets.

A partial payment may be recorded, and its status reported, including the remaining obligation where relevant. The standard does not define installment schedules, payment plans or their management. The protocol does not split an invoice into scheduled installments.

### 7.4 Prepayment requirements

A supplying agency MAY require payment before fulfilling a specific resource-sharing request. Prepayment requirements may vary according to the requested service, material, applicable agreement or transaction.

Where prepayment requires explicit agreement, the supplying agency SHALL communicate the requirement using `prepaymentRequired` within `conditionInfo`. This requirement MAY be proposed independently of lending or monetary conditions.

| Value | Meaning |
|---|---|
| `Y` | Payment SHALL be received and verified before dependent fulfillment. |
| `N` | Prepayment is not required for the proposed transaction. |

```xml
<conditionInfo>
    <conditionSetId>REQ-2027-001-001</conditionSetId>
    <proposalExpiresAt>2027-01-20T17:00:00Z</proposalExpiresAt>
    <prepaymentRequired>Y</prepaymentRequired>
</conditionInfo>
```

Omission of `prepaymentRequired` does not override established payment terms between the participating agencies.

Accepting a condition set that includes a prepayment requirement constitutes agreement to that requirement, not confirmation that payment has occurred.

Payment is performed externally. Payment information and financial resolution MAY subsequently be communicated using `financialInfo` and existing notification mechanisms.

## 8. Financial status and closure

Financial status and the existing fulfillment status represent independent aspects of the transaction. The completion of a loan or copy does not necessarily settle a charge. Payment may also be completed before fulfillment.

### 8.1 Overall financial status

The following closed-code list is proposed for review:

| Value | Meaning |
|---|---|
| `Outstanding` | One or more financial obligations remain unresolved. |
| `PartiallySettled` | Part of the financial obligation has been resolved; some obligation remains. |
| `Settled` | All financial obligations tracked in the transaction have been resolved, whether by payment, waiver, write-off or another accepted arrangement. |
| `Disputed` | An assessment or financial obligation is contested. |
| `ClosedExternally` | Further financial tracking is outside the ISO 18626 transaction; payment is not asserted. |

Where no financial information is exchanged, no financial status needs to be generated solely to complete fulfillment. A fulfillment transaction may close when its fulfillment workflow permits closure, and either financial tracking is not applicable, all tracked obligations have been resolved, or tracking has been transferred externally. Outstanding tracked obligations prevent financial closure even when fulfillment is complete.

External closure does not itself discharge the obligation, and SHALL NOT be interpreted as evidence of payment, waiver or settlement.

### 8.2 Line-item and invoice status

Both line items and invoices need their own status, including `Waived` and `WrittenOff`. The following closed values are proposed for both contexts:

| Value | Meaning |
|---|---|
| `Outstanding` | Assessed or invoiced amount remains unresolved. |
| `PartiallySettled` | Part of the obligation has been resolved. |
| `Settled` | The obligation has been fully resolved. |
| `Disputed` | The amount, responsibility or validity is contested. |
| `Waived` | The supplier releases the responsible agency from the obligation. |
| `PartiallyWaived` | The supplier releases the responsible agency from part, but not all, of the assessed or invoiced obligation; a remaining amount is unresolved. |
| `WrittenOff` | The supplier ceases collection under its accounting policy; this does not attest to payment or waiver. |

A partial waiver SHALL identify the amount waived and the affected obligation. It does not constitute payment, nor does it release the responsible agency from the remaining obligation.

These statuses have their own scope. Waiver or write-off of one line item does not necessarily close an invoice or the financial transaction. A mixture of resolved, waived, and written-off items may support overall financial closure if no tracked financial obligations remain.

Payment status is distinct from invoice or charge status. Candidate payment values for the code-list review include `Pending`, `Authorized`, `InProcess`, `PartiallyPaid`, `Paid`, `Declined`, `Failed`, `PartiallyRefunded`, `Refunded` and `Reversed`. The final list should reconcile the committee's PaymentStatus vocabulary; `Waived` and `WrittenOff` describe obligations, not payment outcomes. For clarity, a payment authorization is not receipt or settlement of funds.

## 9. Financial adjustments

Only the supplying agency SHALL originate an adjustment to its assessed charge or issued invoice. An adjustment SHALL NOT increase the previously established amount of the affected obligation. Adjustments are communicated through existing supplier notification mechanisms.

Financial adjustments are separate, individually identifiable events. They reference an existing line item or invoice and report its revised amount, rather than a difference to be subtracted from its previous amount. A new assessment or payment event SHALL NOT be represented as an adjustment. Implementations SHALL retain sufficient history to reconcile original assessments, issued invoices and successive adjustments.

### 9.1 Adjustment structure

An optional `adjustments` container holds one or more `adjustment` elements. Each adjustment SHALL refer to exactly one existing line item or invoice within the relevant financial transaction.

| Element | Occurrence | Semantics |
|---|---|---|
| `adjustmentId` | Mandatory, non-repeatable. | Supplier-assigned, non-blank identifier unique within the supplier financial transaction. |
| `appliesToLineItemId` | Optional, non-repeatable. Mandatory for a line-item adjustment and omitted for an invoice adjustment. | Identifies the existing assessed line item to which the adjustment applies. |
| `appliesToInvoiceId` | Optional, non-repeatable. Mandatory for an invoice adjustment and omitted for a line-item adjustment. | Identifies the existing invoice in the context of its issuer. |
| `revisedAmount` | Mandatory, non-repeatable. | Revised assessed or invoiced amount expressed as a non-negative decimal in the explicitly stated transaction-level currency. |
| `adjustmentReason` | Optional, non-repeatable. | Open string describing the reason for the adjustment; no prescribed code list. |

The revised amount is the resulting amount of the affected obligation, not the difference between the original and revised assessment, and not a balance after payments. Zero may represent a reduction of the entire assessed or invoiced amount. Successive adjustments against the same target are permitted. A newly applied adjustment SHALL NOT increase the currently established amount.

Each adjustment identifier SHALL be immutable. Retransmission of an already recorded adjustment with the same identifier and content SHALL NOT change the amount again. Reuse of an identifier with different content SHALL be treated as a conflict. A delayed adjustment SHALL NOT restore an earlier, higher amount. Where message ordering or correlation cannot be established, implementations SHALL reconcile the authoritative amount with the supplying agency rather than increase the obligation.

### 9.2 Line-item adjustments

A line-item adjustment references the original line-item identifier. The line item retains its identity, cost type and assessment history. Unaffected line items need not be retransmitted.

For example, the supplier originally assesses USD 10.00 for shipping (line item `002`) and subsequently revises that charge to USD 5.00. The total transaction assessment changes from USD 35.00 to USD 30.00:

```xml
<financialInfo xmlns="http://illtransactions.org/2027/iso18626">
    <supplyingAgencyFinancialTransactionId>SUP-FIN-001</supplyingAgencyFinancialTransactionId>
    <currencyCode>USD</currencyCode>
    <adjustments>
        <adjustment>
            <adjustmentId>ADJ-001</adjustmentId>
            <appliesToLineItemId>002</appliesToLineItemId>
            <revisedAmount>5.00</revisedAmount>
            <adjustmentReason>Shipping cost reduced.</adjustmentReason>
        </adjustment>
    </adjustments>
    <totalAmount>30.00</totalAmount>
</financialInfo>
```

If the supplier subsequently revises shipping to USD 3.00, a new adjustment identifier SHALL be used, and the revised amount SHALL be USD 3.00, not USD 2.00.

### 9.3 Invoice-level adjustments

An invoice may be adjusted independently of its underlying line items. An invoice-level adjustment references the existing invoice identifier and reports the revised invoiced amount without requiring the supplier to redistribute that adjustment across individual charges. The previously established amount attributable to the transaction SHALL be known before applying an invoice-level adjustment.

Where an invoice covers multiple resource-sharing transactions, the revised amount communicated within a transaction SHALL be the amount of the invoice attributable to that transaction. The supplier is responsible for establishing that allocation. The full invoice amount SHALL NOT be applied as a separate obligation to every associated transaction.

For example, the revised USD 30.00 assessment above is invoiced under `INV-001`. The supplier subsequently grants a further USD 3.00 invoice-level reduction, leaving the itemized charges unchanged and revising the invoiced amount to USD 27.00:

```xml
<financialInfo xmlns="http://illtransactions.org/2027/iso18626">
    <supplyingAgencyFinancialTransactionId>SUP-FIN-001</supplyingAgencyFinancialTransactionId>
    <currencyCode>USD</currencyCode>
    <adjustments>
        <adjustment>
            <adjustmentId>ADJ-002</adjustmentId>
            <appliesToInvoiceId>INV-001</appliesToInvoiceId>
            <revisedAmount>27.00</revisedAmount>
            <adjustmentReason>Invoice-level discount.</adjustmentReason>
        </adjustment>
    </adjustments>
    <totalAmount>27.00</totalAmount>
</financialInfo>
```

The revised invoice amount and the underlying line-item assessments are distinct records of the same obligation, not additive charges. A reduction already reflected in a line-item adjustment SHALL NOT be counted again when the associated invoice is revised. Where an invoice-level adjustment changes the effective transaction assessment, the supplier SHALL communicate the revised transaction total to support reconciliation. The standard does not define credit notes or credit memos.

### 9.4 Relationship to waivers, refunds and conditional negotiation

A monetary waiver may be communicated by adjusting a line item or invoice, with the applicable `PartiallyWaived` or `Waived` status. The amount waived may be derived from the previous and revised amounts; the same waiver SHALL NOT be applied twice merely because both the revised amount and a status update are received. A write-off is not automatically a reduction of the responsible agency's obligation.

An adjustment does not assert the receipt or return of funds. A refund of a previously received payment is a separate payment event, even where it results from a downward adjustment or waiver.

Where an increase is necessary before fulfillment, any additional required authorization SHALL be obtained using conditional negotiation. An accepted condition set SHALL NOT be modified; changed agreed terms require a retry, in accordance with the conditional negotiation framework. The supplier SHALL NOT use an adjustment to bypass an agreed cost, charge ceiling or applicable obligation. Subsequent obligations arising independently of initial fulfillment, including lost and damaged material, are addressed separately.

The adjustment element names and XSD constraints are proposed for schema review.

## 10. Message and notification semantics

| Mechanism | Use |
|---|---|
| Initial `request` | Communicate financial responsibility or relevant requester financial identifiers, where required. |
| Supplier `RequestResponse` | Communicate applicable initial assessment or financial information. |
| Supplier `StatusChange` | Communicate financial information accompanying a fulfillment status change. |
| Supplier `Notification` | Assessment, invoicing, adjustment, payment confirmation, waiver, write-off or external closure independently of fulfillment status. |
| Requester `Notification` | Payment information, references or other relevant financial updates. |
| Requester `StatusRequest` | Request current applicable fulfillment and financial status information. |
| Supplier `StatusRequestResponse` | Report the requested current status information. |

No separate FinancialUpdate action or financial response message is required for these use cases. RequestResponse remains restricted to the first response. Existing supplier messages retain their required `messageInfo` and `statusInfo` fields; a financial-only notification does not assert a new fulfillment status or change the fulfillment status's last-change timestamp.

Supplier-initiated inquiries about payment status, including requests for confirmation or proof of payment, are outside the protocol's scope. Such inquiries may be handled through external financial or administrative channels. This does not preclude a requesting agency from communicating payment information voluntarily through an existing Notification. 

A financial message SHALL communicate the information relevant to its event, not retransmit the history of financial information. Omission of a previously reported field or charge does not cancel, delete, settle or waive it. Implementations SHALL use existing identifiers and relevant financial identifiers to correlate updates, retain prior information and prevent duplicate assessment or settlement.

An acknowledgment of a protocol message does not accept proposed costs or establish payment. The conditional framework governs cost agreement. The supplier confirms assessed charges and verified settlement; a requester may report evidence of payment but does not independently establish the supplier's financial closure.

## 11. Illustrative transactions

These illustrations use hypothetical identifiers and proposed financial syntax. XML fragments omit mandatory enclosing headers and message elements unless shown. 

### 11.1 Reciprocal lending or established external billing

Agencies operating under reciprocal lending agreements or established external billing arrangements MAY use the ordinary ISO 18626 fulfillment workflow without exchanging financial information. The applicable lending and billing terms remain governed by those arrangements. Where financialInfo is not used, agencies need not generate financial statuses or communicate financial closure before completing the resource-sharing transaction.

### 11.2 Charges exceeding maximum cost

The requester authorizes USD 25.00 through `billingInfo/maximumCosts`. The supplier proposes USD 35.00 using `conditionInfo` (not `offeredCosts` or `financialInfo`). The requester accepts the complete proposal by its identifier. The supplier subsequently assesses USD 35.00 in `financialInfo`. The agreed terms are retained, but not repeated merely to communicate the assessment. If the requester rejects the condition set, the negotiation ends as specified in `conditionals.md`.

### 11.3 Invoice issuance and external financial closure

The supplier sends a notification identifying the invoice and the related line items:

```xml
<financialInfo xmlns="http://illtransactions.org/2027/iso18626">
    <supplyingAgencyFinancialTransactionId>SUP-FIN-001</supplyingAgencyFinancialTransactionId>
    <currencyCode>USD</currencyCode>
    <invoiceInfo>
        <invoiceId>INV-2027-018</invoiceId>
        <invoiceDate>2027-01-15</invoiceDate>
        <invoiceDueDate>2027-02-15</invoiceDueDate>
        <invoiceAmount>35.00</invoiceAmount>
        <appliesToLineItemId>001</appliesToLineItemId>
        <appliesToLineItemId>002</appliesToLineItemId>
        <invoiceStatus>Outstanding</invoiceStatus>
    </invoiceInfo>
</financialInfo>
```

The same invoice may include charges for other resource-sharing transactions. For example, a supplier may run a monthly report of qualifying requests, issue one consolidated invoice and associate its identifier with each request in the report. Each request retains its own identifiers, allocated charges and financial status. The supplier may apply appropriate financial status updates to those requests through its local or external reconciliation process. Where those updates are communicated through ISO 18626, each notification identifies the applicable request and shared invoice reference; unrelated charges are not repeated. Where payment is managed outside the ILL system, the supplier may report:

```xml
<financialInfo xmlns="http://illtransactions.org/2027/iso18626">
    <supplyingAgencyFinancialTransactionId>SUP-FIN-001</supplyingAgencyFinancialTransactionId>
    <financialStatus>ClosedExternally</financialStatus>
</financialInfo>
```
The invoice may remain outstanding in the external financial system; the ClosedExternally status does not indicate that payment has been received or that the financial obligation has been discharged. Once fulfillment is complete and no further protocol-level financial tracking is required, the resource-sharing transaction may close.

For networks that want to retain transaction-level financial tracking, individual transactions may be reported as `Settled` once all associated financial obligations are resolved.

```xml
<financialInfo xmlns="http://illtransactions.org/2027/iso18626">
    <supplyingAgencyFinancialTransactionId>SUP-FIN-001</supplyingAgencyFinancialTransactionId>
    <financialStatus>Settled</financialStatus>
</financialInfo>
```

### 11.4 Payment before fulfillment

The requester initiates payment through the appropriate external service. A requester `Notification` reports the relevant payment and its reference. The supplier independently verifies the payment, then reports the appropriate verified payment and financial status. Fulfillment proceeds once applicable prerequisites are satisfied. A new request is unnecessary.

Illustrative requester payment notification fragment:

```xml
<financialInfo xmlns="http://illtransactions.org/2027/iso18626">
    <requestingAgencyFinancialTransactionId>REQ-FIN-052</requestingAgencyFinancialTransactionId>
    <supplyingAgencyFinancialTransactionId>SUP-FIN-002</supplyingAgencyFinancialTransactionId>
    <currencyCode>EUR</currencyCode>
    <paymentInfo>
        <paymentReference>DEMO-PAY-013</paymentReference>
        <paymentMethod>CreditCard</paymentMethod>
        <paymentStatus>InProcess</paymentStatus>
        <paymentDate>2027-01-15</paymentDate>
        <paymentAmount>13.00</paymentAmount>
    </paymentInfo>
</financialInfo>
```

The supplier's confirmation of message receipt does not confirm payment. A later supplier notification can report the amount verified as applied, using the relevant references, and `Settled` once all tracked obligations have been resolved.

### 11.5 Payment after fulfillment and partial payment

The supplier completes the fulfillment workflow while the assessed financial obligation remains outstanding. An external payment of USD 20.00 against an assessed USD 35.00 is verified. The supplier communicates relevant payment and invoice/charge status updates; the overall financial status is `PartiallySettled`. A subsequent verified payment or other resolution may close the obligation. There is no installment agreement.

### 11.6 Waiver or write-off

The supplier may notify the requester that a specified line item is waived or written off. The financial identifier, line-item identifier and relevant status communicate the event; prior charges not affected by the notice remain unchanged. An invoice-level waiver or write-off references the invoice rather than implying payment. Overall financial status changes only when the applicable tracked obligations have been resolved.

### 11.7 Cancellation, resupply and corrections

Cancellation without a charge does not require negotiation or a financial record. A previously authorized cancellation charge may be assessed and reported with the cancellation response. If supply fails, the supplier may reduce or waive an already assessed charge under the applicable terms. An unauthorized charge cannot be created merely by sending a cancellation notification.

Resupply of incorrect material does not independently authorize duplicate charges. Any reduction to a prior assessment is communicated against the original financial and line-item identifiers. The applicable fulfillment, conditional and error-handling procedures remain authoritative.

### 11.8 Consortial settlement and taxes

For a network clearing service, assessed charges may include separate service, shipping and tax line items in one currency. The supplier reports the charges as assessed, and an applicable account, voucher, IFM or other payment/settlement reference may be reported when available. The transaction can be settled when verified, or closed externally where the network handles subsequent accounting. The requesting agency need not reproduce tax or currency calculations.

Where reciprocal lending activity is reconciled through an established account, agencies MAY identify the billing arrangement using `billingMethod` with the value `Account`. Counting transactions, calculating net balances and settling periodic obligations remain outside the scope of the protocol. The resulting invoice associations and financial status updates may be recorded against each affected request, as described in Sections 7.2 and 11.3. Using an account does not imply that individual transactions are free of charge or that payment has been received. Where no transaction-level financial data is exchanged, the ordinary fulfillment workflow remains sufficient. Identification of the applicable network or interagency agreement, including where agencies participate in multiple overlapping arrangements, is covered under Broker/Network to Network functionality.

### 11.9 Priority service and service charges

A requesting agency requests priority processing using the existing `serviceInfo/serviceLevel` element. The supplier offers the requested service for USD 25.00 rather than its standard service charge of USD 15.00. The priority service level identifies the service requested or supplied; the cost type identifies the nature of the charge. A separate rush or priority cost type is not required.

If the requester has authorized USD 30.00 through `billingInfo/maximumCosts`, the supplier may assess the USD 25.00 charge using the existing `Service` cost type without initiating conditional negotiation solely on the basis of cost. If the requester has authorized only USD 20.00, the supplier SHALL obtain acceptance of the additional financial terms through the conditional negotiation workflow before incurring the dependent fulfillment obligation.

The supplier MAY report the USD 25.00 as a single service charge, or itemize it as a USD 15.00 standard service charge and a USD 10.00 priority surcharge using separate line-item identifiers and the same `Service` cost type. Where itemized, the total remains USD 25.00; it is not an additional charge. All monetary amounts are expressed in the transaction currency.

**1. Requesting agency — initial request** - The requester requests rush processing and authorizes costs up to USD 30.00.
```xml
<serviceInfo>
    <serviceType>Loan</serviceType>
    <serviceLevel>Rush</serviceLevel>
</serviceInfo>

<billingInfo>
    <maximumCosts>
        <currencyCode>USD</currencyCode>
        <monetaryValue>30.00</monetaryValue>
    </maximumCosts>
</billingInfo>
```

**2. Supplying agency — financial assessment** - The supplier assesses USD 25.00 for the requested service.

```xml
<financialInfo>
    <supplyingAgencyFinancialTransactionId>SUP-FIN-003</supplyingAgencyFinancialTransactionId>
    <currencyCode>USD</currencyCode>
    <lineItems>
        <lineItem>
            <lineItemId>001</lineItemId>
            <costType>Service</costType>
            <monetaryValue>25.00</monetaryValue>
            <chargeStatus>Outstanding</chargeStatus>
        </lineItem>
    </lineItems>
    <totalAmount>25.00</totalAmount>
    <financialStatus>Outstanding</financialStatus>
</financialInfo>
```

## 12. Extensions and intermediary responsibilities

The standard does not prescribe vendor-specific account formats, consortial accounting policies, financial-system integrations, external exchange-rate data or tax calculation algorithms. These may be communicated using governed extensions where applicable. Extensions shall not duplicate or override core monetary amounts, negotiated obligations or financial status semantics. Extension processing follows the core extension framework, including separation of core and extension validation.

Brokers SHALL preserve financial transaction identifiers, responsible agency identifiers, invoice and payment references, currency, charges, and the provenance of the originating agency. They shall not alter a charge, independently accept terms, or report another agency's payment or financial closure as their own verified decision. Additional directory and broker trust rules will be developed in the network-to-network revision.

## 13. Validation and implementation guidance

Schema validation SHALL be supplemented by application validation of identifier scope, currency consistency, authorized assessments, correction direction, event ordering, applicable invoice and charge relationships, duplicate handling and financial closure. Unknown open-code values are not automatically structural errors but must be processed according to their applicable semantics. 

Omitting previously communicated information from a subsequent message does not invalidate that information.

For example, the supplying agency initially communicates:
- Service fee: $25
- Shipping fee: $10
- Financial responsibility: Requesting agency
- Financial status: Outstanding

Later, the supplier sends a notification adjusting the shipping fee to $5. The notification need not repeat the service fee, financial responsibility, or financial status.
