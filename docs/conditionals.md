# ISO 18626 Conditional Negotiation Framework (Draft)

**Target:** ISO 18626:2027  
**Status:** Working draft v0.19 for WG4 discussion, 28 December 2026  
**Dependency:** Extension framework in `extensions.md`; subsequent financial and error-handling revisions.  
**Proposed branch:** `3--conditions`, based on `2--extensions`; the initial pull request targets `2--extensions`, not `main`.

This document describes the proposed functionality, syntax, and use of conditional negotiations between resource-sharing agencies. It is not an adopted standard. The XML fragments illustrate proposed additions to the schema; a revised XSD candidate is under review and has not been committed. Upper-case SHALL, SHOULD and MAY identify proposed normative requirements. Items explicitly marked open are not yet committee decisions.

## 1. Purpose and scope

Conditional negotiation allows a requesting agency and a prospective supplying agency to agree to the terms under which an existing interlibrary loan, copy or other supported resource-sharing service may be fulfilled. A supplying agency may request agreement to lending restrictions, financial terms, other obligations, or a combination of these. Either agency may initiate a condition set, accept or reject the other agency’s proposal, or issue a counterproposal. An issuing agency may withdraw its own outstanding proposal.

The framework provides:

- A structured, machine-processable proposal and decision mechanism.
- An explicit distinction between negotiation and the supplier's commitment to fulfillment.
- Identification of the complete set of proposed and agreed conditions.
- Support for multiple rounds of bilateral negotiation without creating a new resource-sharing transaction.
- Support for proposal expiration, duplicate-safe processing and extension-defined conditions.
- Preservation of agreements, restrictions and provenance across intermediaries.

This is not a general-purpose multi-party contract or invoicing protocol. It does not prescribe local staff interfaces, institutional approval processes or the calculation and settlement of charges.

### 1.1 Applicability of conditional negotiation

Conditional negotiation is a core capability of ISO 18626:2027. Using conditional negotiation in any individual transaction is optional. The core capability defines interoperable syntax and semantics when used; it does not require all messages or transactions to carry conditional data. Detailed implementation conformance requirements remain a matter for the standard’s conformance provisions.

In self-contained resource-sharing groups, reciprocal arrangements, or networks with established lending policies, the agencies may already have agreed the terms of fulfillment. A request may require no additional agreement, including when no lending conditions apply between the parties. Other transactions may carry existing service, delivery, cost or loan restrictions without requiring a new negotiated agreement. These are distinct situations from an outstanding proposal.

Where no additional conditions require agreement, agencies SHALL use the ordinary ISO 18626 request, agency-message, and confirmation workflow. They SHALL NOT be required to initiate conditional negotiation, use a conditional pending status, generate a proposal identifier, issue an acceptance of nonexistent conditions, or send empty condition structures. Existing restrictions and obligations still apply where relevant; omitting a condition set does not, by itself, mean a service is free or unrestricted.

Only where fulfillment depends on new agreement is the conditional negotiation mechanism invoked. The parties SHALL then use the structured negotiation semantics defined in this document. A transaction for which no new agreement was initially required may enter conditional negotiation before fulfillment, including after an initial `WillSupply`, if the supplier subsequently identifies terms requiring agreement. The supplier SHALL suspend fulfillment until the necessary agreement is established and SHALL NOT bypass a required agreement merely because negotiation was not initially expected. This provision does not permit reopening an accepted condition set; changed agreed terms require a retry.

The July 2025 functional specification for implementing conditionals between Alma/Rapido and ReShare/CrossLink under ISO 18626:2017 is the historical functional rationale. Its free-text and status-based workarounds are superseded by the proposed core mechanism. In particular, the committee did not support using `ExpectToSupply` as the negotiation state.

## 2. Definitions and actors

| Term | Meaning |
|---|---|
| Requesting agency | Agency requesting fulfillment, directly or through an authorized intermediary. |
| Supplying agency | Agency responsible for the fulfillment decision and supplier transaction status. |
| Broker or intermediary | Entity that facilitates message exchange between requesting and supplying agencies. Its forwarding role does not confer authority to bind either agency to conditions. |
| Condition | A proposed restriction, obligation or term governing fulfillment. |
| Condition set | A complete, identifiable bundle of proposed terms, accepted or rejected as a whole. |
| Counterproposal | A replacement condition set proposed by the recipient of an outstanding offer. |
| Agreement | The complete condition set accepted by the other agency before expiry and while it remains valid. |
| Applied restriction | An agreed condition that governs subsequent fulfillment, access, use, renewal or return. |
| Financial transaction | An assessment, adjustment, invoice, payment, settlement or other financial event, distinct from negotiation of its terms. |

A broker SHALL NOT accept conditions on behalf of a requesting or supplying agency. Acceptance SHALL originate from the agency responsible for fulfilling the obligations established by the condition set. A broker MAY transmit an acceptance issued by that agency, preserving the identity of the accepting agency and the integrity of the accepted condition set. A broker that is itself the requesting or supplying party MAY accept conditions binding itself in its own capacity, not on behalf of another institution. The capacity in which it acts SHALL be distinguishable from its role as an intermediary.

## 3. Core design principles

1. Conditional negotiation is a core protocol capability, not an extension or free-text convention.
2. Existing ISO 18626 message types are used; no new top-level message types are proposed.
3. Negotiation takes place within the same supplier transaction. It is not a retry, new request or new rota entry.
4. Each proposal is immutable and uniquely identifiable within that transaction, and decisions refer to the exact proposal.
5. A recipient accepts or rejects an entire condition set. Rejection terminates negotiation. Partial acceptance is not supported. A counterproposal is a new, complete set, not a patch to the preceding proposal. Every proposal, including every counterproposal, has its own mandatory expiration date/time; expiry of the outstanding unresolved proposal ends the supplier transaction as `Unfilled`. No protocol-wide or transaction-level negotiation timer exists.
6. Financial conditions describe economic terms of an offer; financial information describes financial transaction events.
7. The supplying agency remains authoritative for its fulfillment status. An acknowledgment of a protocol message is not an acceptance of its proposed commercial or lending terms.
8. The supplying agency SHALL NOT commit to or perform dependent fulfillment while required conditions remain unresolved.
9. Accepted condition sets SHALL NOT be renegotiated or modified. A new attempt on changed terms requires the existing retry procedure. Accepted obligations remain tied to the transaction and carry through to fulfillment.
10. Extension-specific taxonomies may be used without replacing the core negotiation mechanism.
11. Facilitating a transaction does not confer authority to bind another institution. Acceptance is the decision of the agency assuming the obligations; brokers may relay, but SHALL NOT originate acceptance on behalf of that agency.

Non-conditional requests continue to use the existing workflow. Conditional negotiation structures are optional in ordinary messages. A supplier SHALL NOT introduce a conditional pending state solely because it supports conditional negotiation or because established terms already apply; these states indicate an actual outstanding agreement.

## 4. Status model and workflow

### 4.1 Status semantics

| Status | Meaning | Next decision |
|---|---|---|
| `RequestReceived` | Supplier has received the request. | Supplier evaluates the request. |
| `ExpectToSupply` | Supplier anticipates that fulfillment may be possible. | Supplier continues evaluation. |
| `ConditionsPending` | A supplier proposal awaits agreement from the requester. | Requesting agency. |
| `CounterConditionsPending` | A requester-originated proposal (initial proposal or counterproposal) has been received and is awaiting the supplier’s decision. | Supplying agency. |
| `WillSupply` | Supplier has committed to fulfillment; all currently identified required negotiations are resolved. | Supplier fulfills when prerequisites are satisfied, or enters conditional negotiation before fulfillment if previously unidentified terms require a first agreement. |
| `Unfilled` | Supplier has decided not to fulfill the request. | Requester may act according to its routing policy. |

`ConditionsPending` and `CounterConditionsPending` are proposed additions to the existing closed status code list. They identify the party whose response is outstanding, not the number of negotiation rounds.

`ExpectToSupply` SHALL NOT be redefined to mean that acceptance of conditions is outstanding. It is not a required predecessor of either conditional status. A supplier may issue a proposal directly after receiving a request, for example when its collection policy determines the applicable terms.

### 4.2 Illustrative transitions — three entry paths

A supplier may use the optional `ExpectToSupply` status during evaluation, or omit it entirely. The following three entry paths use the same conditional negotiation semantics and differ only in when they identify the need for a new agreement. `ExpectToSupply` is not a prerequisite of either `ConditionsPending` or `WillSupply`.

#### 4.2.1 Flow 1 — Supplier uses ExpectToSupply

```mermaid
flowchart TD
    A["RequestReceived"] --> B["ExpectToSupply"]
    B -->|"New agreement required"| C["ConditionsPending"]
    B -->|"No new agreement required"| E["WillSupply"]
    C -->|"Requester accepts, and supplier commits"| E
    C -->|"Requester counterproposes and supplier needs time"| D["CounterConditionsPending"]
    C -->|"Requester counterproposes and supplier immediately accepts and commits"| E
    D -->|"Supplier counterproposes"| C
    D -->|"Supplier accepts and commits"| E
    C -->|"Requester rejects or proposal expires"| F["Unfilled"]
    D -->|"Supplier rejects or proposal expires"| F
    E -->|"Fulfillment prerequisites satisfied"| G["Existing fulfillment workflow"]
```

`ExpectToSupply` is a preliminary evaluation status, not the negotiation state or an authorization to fulfill.

#### 4.2.2 Flow 2 — Supplier identifies conditions after an initial WillSupply

```mermaid
flowchart TD
    A["RequestReceived"] --> B["WillSupply - initial commitment"]
    B -->|"Previously unidentified terms require agreement before fulfillment"| C["ConditionsPending"]
    B -->|"No new agreement required and prerequisites satisfied"| G["Existing fulfillment workflow"]
    C -->|"Requester accepts and supplier commits"| E["WillSupply"]
    C -->|"Requester counterproposes and supplier needs time"| D["CounterConditionsPending"]
    C -->|"Requester counterproposes, and supplier immediately accepts and commits"| E
    D -->|"Supplier counterproposes"| C
    D -->|"Supplier accepts and commits"| E
    C -->|"Requester rejects or proposal expires"| F["Unfilled"]
    D -->|"Supplier rejects or proposal expires"| F
    E -->|"Fulfillment prerequisites satisfied"| G
```

A supplier may have reported `WillSupply` before identifying a requirement for a new agreement (for example, special handling requirements discovered when retrieving an item). Where no condition set has previously been accepted, and fulfillment has not begun, the supplier SHALL enter `ConditionsPending` when issuing the newly required proposal and SHALL suspend fulfillment until the conditions have been accepted and all applicable prerequisites satisfied. The supplier reports `WillSupply` again when it is able to commit on the agreed terms. This path is not a means of renegotiating an accepted set, which remains immutable, or imposing new conditions retroactively after fulfillment. Changed accepted terms require a retry.

#### 4.2.3 Flow 3 — Supplier enters ConditionsPending directly after RequestReceived

```mermaid
flowchart TD
    A["RequestReceived"] -->|"New agreement required"| C["ConditionsPending"]
    A -->|"No new agreement required"| E["WillSupply"]
    C -->|"Requester accepts, and supplier commits"| E
    C -->|"Requester counterproposes and supplier needs time"| D["CounterConditionsPending"]
    C -->|"Requester counterproposes and supplier immediately accepts and commits"| E
    D -->|"Supplier counterproposes"| C
    D -->|"Supplier accepts and commits"| E
    C -->|"Requester rejects or proposal expires"| F["Unfilled"]
    D -->|"Supplier rejects or proposal expires"| F
    E -->|"Fulfillment prerequisites satisfied"| G["Existing fulfillment workflow"]
```

A supplier that does not implement or use `ExpectToSupply` may enter `ConditionsPending` directly if it needs to negotiate terms. It reports `WillSupply` directly for ordinary fulfillment or once required conditions have been agreed, and it can commit to supply. It is not required to report `ExpectToSupply` at any point.

In all three flows, a path into `WillSupply` without negotiation applies to ordinary transactions requiring no new agreement. An immediately accepted initial requester proposal may also lead directly to `WillSupply`, with `ConditionsAccepted` and the accepted set reference. No unresolved condition set may be bypassed. The diagrams omit withdrawal, cancellation, other failure paths, initial requester proposal details and existing post-fulfillment states. They are not complete ISO 18626 transaction state machines. Expiration of the currently outstanding unresolved proposal SHALL end negotiation and result in the supplier reporting `Unfilled` with reason `ConditionsExpired`. Expiration of an already superseded or accepted proposal does not end the transaction.

A requester sending a counterproposal does not itself change the supplier's reported status. The supplier communicates `CounterConditionsPending` after receiving and recognizing a valid counterproposal. A supplier that immediately accepts a counterproposal MAY report the resulting decision and `WillSupply` without an intermediate `CounterConditionsPending` notification. If the counterproposal remains pending, the supplier SHALL report that state.

### 4.3 Proposal lifecycle (separate from transaction status)

A condition set may be outstanding, accepted, rejected, superseded, withdrawn or expired. Rejection terminates negotiation. A counterproposal supersedes only the outstanding proposal, not the negotiation. Only the issuer may withdraw its own outstanding proposal. Effective withdrawal terminates negotiation; before dispatch, the supplier reports `Unfilled`, and a subsequent attempt requires a retry. After dispatch, the existing recall workflow applies. These are logical proposal states, not additional resource-sharing status codes.

A proposal SHALL have at most one effective terminal disposition. A retransmission SHALL NOT create a second agreement, charge authorization, or fulfillment action. The supplier is responsible for coordinating the authoritative disposition of proposals for its transaction, including where messages cross or arrive out of order.

## 5. Proposal identification, duration and revision

### 5.1 Identifiers

| Element | Occurence | Semantics |
|---|---|---|
| `conditionSetId` | Mandatory, non-repeatable. | Non-blank identifier unique within the supplier transaction, allocated by the proposing agency without collision. |
| `previousConditionSetId` | Optional, non-repeatable. Mandatory when submitting a counterproposal; omitted from the initial proposal. | Identifies the preceding outstanding proposal being replaced; required for a counterproposal. |
| `proposalExpiresAt` | Mandatory, non-repeatable. | Required UTC date-time at or after which the outstanding proposal cannot be accepted or counterproposed. |

The existing requesting and supplying agency identifiers and request identifiers remain the context of the negotiation. A proposal identifier alone SHALL NOT identify a transaction or authorize a decision. Agencies SHALL retain the original transaction identifiers throughout negotiations with the same supplier. When the supplier has allocated its request identifier, it SHALL be included consistently in negotiation messages.

Proposal identifiers SHALL follow the requestingAgencyRequestId-00x convention: the existing `requestingAgencyRequestId` followed by a hyphen and a sequential proposal number, for example `123456-001`, `123456-002` and `123456-003` for request identifier 123456. The prefix is available from the initial request, before supplier request identifier allocation. The examples use at least three digits, not a maximum of 999 generations. Uniqueness and generation ordering are scoped to the requesting and supplying agencies and their supplier transaction; the supplier is authoritative for collision and concurrent-event disposition. At most one proposal SHALL be outstanding for the supplier transaction under the proposed model. A counterproposal references the preceding set and provides a complete replacement set with a new identifier. When the replacement is recognized as valid before the outstanding set expires, the preceding outstanding set is superseded and no longer acceptable. Every replacement carries its own expiration date/time. A failed or unrecognized counterproposal does not by itself invalidate the existing proposal or extend its deadline.

The participants SHALL retain sufficient history to correlate replies and preserve the terms of an agreement. Receipt of the same proposal identifier with materially different terms SHALL be treated as a conflict, not a revision.

### 5.2 Expiration

Every proposal SHALL contain exactly one `proposalExpiresAt` value, expressed as a UTC date/time. This requirement applies equally to initial proposals, requester counterproposals, and subsequent supplier counterproposals. The deadline is established for that proposal and is binding. Retransmission, delayed acknowledgment, a status inquiry or the passage of time SHALL NOT extend it. A valid counterproposal recognized before expiry supersedes the earlier proposal and establishes a new outstanding condition set with its own required expiration date/time.

If the currently outstanding proposal or counterproposal reaches its expiry without an effective acceptance or a valid superseding proposal, the supplying agency SHALL terminate conditional negotiation and report `Unfilled` with `reasonUnfilled` of `ConditionsExpired`. This applies in both `ConditionsPending` and `CounterConditionsPending`; the same disposition applies even if an intermediate pending-status notification was omitted. The supplier remains authoritative for the transaction status. A broker SHALL NOT independently report that status on the supplying agency's behalf merely because it observed expiry.

An expired outstanding condition set SHALL NOT be accepted, counterproposed or reactivated. A subsequent attempt to obtain fulfillment from that supplier follows the applicable existing retry or new-request procedures; it is not another generation of the expired negotiation. Expiry of a previously superseded, accepted or otherwise resolved set SHALL NOT change the currently outstanding proposal or an established agreement. A duplicate of an earlier effective acceptance is correlated with the existing disposition and SHALL NOT establish a new agreement.

There SHALL be no overall negotiation expiration timer or protocol-imposed maximum number of counterproposal generations. The agencies may continue to issue successive valid complete counterproposals, each with its own identifier and mandatory expiry, as long as the outstanding proposal is superseded before it expires. The deadline of a replacement may differ from that of its predecessor; the original deadline is not an overall cap. Normal existing cancellation or non-fulfillment procedures remain available independently of proposal expiry. Expiration does not, by itself, initiate a new request, authorize payment, or transfer responsibility to another supplier.

**Concurrency and expiration:** The supplying agency SHALL be authoritative for the effective disposition of the current outstanding condition set, including the ordering of simultaneous or intersecting acceptance, rejection, counterproposal, withdrawal and expiry events. Only a decision that refers to the currently outstanding set and takes effect before its expiry may change its disposition. The proposer SHALL NOT revise its own outstanding proposal while it is under review; a valid counterproposal by the recipient supersedes it with a new complete set and its own expiry. A sender's timestamp alone SHALL NOT authorize a late decision. Implementations SHALL prevent conflicting terminal outcomes; exact synchronization, event serialization and duplicate handling are implementation details within these rules.

If an effective acceptance precedes a withdrawal, the accepted terms remain binding and cannot be withdrawn retrospectively. If withdrawal takes effect before acceptance, the withdrawn set cannot be accepted. Where physical material has nevertheless been shipped after effective withdrawal, the supplier SHALL invoke the existing recall mechanism (`Recalled`), and the requesting agency SHALL return the item using the ordinary return workflow. Failure to return may result in applicable replacement charges under the existing financial and lost-item procedures. Recall does not retrospectively establish acceptance of withdrawn terms. No additional conditional state or action is required.

## 6. Condition categories and syntax

Both issuing agencies SHALL communicate a complete set of terms in `conditionInfo`. Each set SHALL contain at least one substantive condition; an extension may supply the only substantive condition when its agreed semantics permit that use. Empty wrappers and identifiers alone do not constitute an offer. At least one condition category or applicable extension must be present; cross-element semantic rules may require application validation in addition to XSD.

### 6.1 Lending conditions

Lending conditions describe the restrictions or obligations associated with access, handling, use, renewal and return. Many have Boolean semantics: presence of the recognized code expresses the proposed obligation, rather than a separate monetary or numeric value.

Core lending conditions SHALL use the `loanCondition` element and the existing open-code model. The standardized vocabulary provides a common baseline; additional community or network schemes MAY define further values using the applicable open-code scheme mechanism, provided those values express lending conditions within the existing element semantics. Each restriction is conveyed in its own repeatable element, not by concatenating multiple codes into a string. The code and applicable scheme identify the restriction; a bare private code SHALL NOT be assumed to have standardized meaning.

```xml
<lendingConditions xmlns="http://illtransactions.org/2013/iso18626">
    <loanCondition>LibraryUseOnly</loanCondition>
    <loanCondition>NoRenewal</loanCondition>
</lendingConditions>
```

The examples `LibraryUseOnly` (existing) and `NoRenewal` (proposed addition) illustrate the open vocabulary. A syntactically valid unfamiliar code is not by itself an XSD validation failure. However, a receiver SHALL NOT accept a condition set unless it understands and can honor all its binding conditions, including unfamiliar open codes resolved through their applicable schemes. An unknown condition SHALL NOT be silently ignored or treated as optional. The receiving agency may reject the set or propose alternative terms; it must not infer agreement. Accepted restrictions SHALL be carried forward in the relevant fulfillment structures (for example, `deliveryInfo/loanCondition`), with their scheme identity preserved, and enforced by the receiving agency where applicable. Existing open-code occurrences of `loanCondition` should reuse the same datatype and semantics throughout the schema.

#### 6.1.1 Standardized loan-condition vocabulary

The ISO 18626:2021 vocabulary provides the existing baseline (see the [2021 open-code registry](https://illtransactions.org/opencode/2021/) and Annex B). The following existing names are retained; definitions below are summaries, not proposed replacements for their authoritative definitions.

| Existing loanCondition | Meaning |
|---|---|
| `LibraryUseOnly` | Use restricted to the library. |
| `WatchLibraryUseOnly` | Supervised use within the library. |
| `NoReproduction` | Reproduction prohibited. |
| `SignatureRequired` | A signature is required; clarify its scope during vocabulary review rather than assuming a new meaning. |
| `SpecCollSupervReq` | Special-collections supervision required. |

The following additions are included in the new standard; they are not adopted code names or exhaustive requirements. Cultural protocols, handling, and transportation additions are included, but are not exhaustive. Digital-use candidates are retained only when the lender holds copyright or has the permission to license or distribute. Existing values are retained unless a separate vocabulary review justifies a change.  Changes to the open code list may be proposed at any time to the maintenance agency at [https://illtransactions.org].

| Category | Candidate loanCondition | Proposed meaning |
|---|---|---|
| Cultural protocols | `CulturalProtocolsRequired` | Access, use, handling or reproduction of the supplied resource is subject to applicable cultural protocols established by the relevant cultural authority. |
| Loan administration | `NoRenewal` | Renewal is not permitted. |
| Rights-holder digital use | `NoRedistribution` | Onward redistribution of supplied content is prohibited under the applicable rights-holder terms. |
| Rights-holder digital use | `NoTextDataMining` | Text and data mining is prohibited under the applicable rights-holder terms. |
| Rights-holder digital use | `NoGenerativeAIUse` | Use of supplied content with generative AI systems is prohibited under the applicable rights-holder terms; scope requires precise definition. |
| Rights-holder digital use | `DeleteAfterUse` | Supplied digital material must be deleted after the authorized use period where such an obligation is legitimately established; applicability and permitted exceptions require definition. |
| Handling | `SpecialHandlingRequired` | Special handling is required, for example for fragile manuscripts or preservation boxes; communicate specific instructions separately when needed. |
| Handling | `ReturnInOriginalPackaging` | The supplied protective packaging, including preservation boxes where applicable, must be reused for return. |
| Return | `TrackedReturnRequired` | The return shipment must be trackable. |
| Return | `InsuredReturnRequired` | The return shipment must be insured; a required coverage amount belongs in a financial condition. |

The existing `NoReproduction` code is sufficient; no separate photography, scanning or photocopying codes are proposed. Do not add a blanket no-relending code, since central interlibrary loan offices routinely distribute borrowed resources to participating institutions. This does not override other legitimately applicable terms.

**Rights-holder use case:** digital-use restrictions are not inherent lender rights and SHALL NOT be inferred from possession of a physical or digital resource or the lender role. They are intended for circumstances such as manuscripts, archives, or other materials where the supplying library or office holds copyright and is entitled to establish the relevant use conditions. For example, an archive that holds copyright in a digitized manuscript may communicate legitimate restrictions on redistribution or machine processing as conditions of supply. These codes communicate the applicable obligations; they do not create copyright, grant new rights, override applicable permissions and exceptions, or imply that the supplier holds copyright simply by proposing a restriction. The exact scope of digital-use terms, including deletion obligations, must be coordinated with the ebook-lending revision.

Vocabulary review should define the exact actors, actions, scope, applicability and obligations of each code. The applicable code scheme, not the spelling alone, determines its meaning.

#### 6.1.2 Open codes versus structured extensions

Use an open code when a defined value is sufficient to express a restriction within the existing semantics of `loanCondition`. Use a structured core field when one exists for the associated value (for example, an insurance coverage amount), or the extension framework when you need additional parameters, independently governed identifiers, validation rules, or processing behavior. For example, an insurance requirement may be a lending code while the required coverage amount is represented as `financialConditions` using `insuranceCoverage`. A reference to cultural protocols and any applicable obligations may be represented by an extension; the extension does not itself implement the cultural authority’s authorization procedure. Do not encode quantities, dates, URLs, or multiple obligations in a code string. A binding extension uses `mustUnderstand`; a binding open-code condition must also be understood before acceptance, but it does not include an extension processing-level field.

### 6.2 Financial conditions

Financial conditions describe economic terms under which the parties are willing to proceed. This may include a maximum acceptable cost, proposed service or shipping charge, payment method, insurance coverage, or other agreed terms. Financial conditions representing cost categories SHALL use the open-code `costType` vocabulary. Its standardized values provide a common baseline without limiting the list to those values. Monetary conditions SHALL identify both the amount and its currency; applicable charges and the scope of any maximum SHALL be unambiguous.

For discussion, the following example represents a proposed lending charge directly in the condition set, using the existing monetary datatype as the basis of the proposed `amount` element:

```xml
<financialConditions xmlns="http://illtransactions.org/2013/iso18626">
    <financialCondition>
        <costType>serviceFee</costType>
        <amount>
            <currencyCode>USD</currencyCode>
            <monetaryValue>30.00</monetaryValue>
        </amount>
    </financialCondition>
</financialConditions>
```

### 6.2.1 Core cost types for financial conditions

The following values are proposed for the standardized open-code `costType` list. Code spellings are case-sensitive; the table captures the agreed initial values, with working definitions to be reviewed in the Financial Tags phase. These values are not exhaustive. Additional cost categories may be defined through the applicable open-code scheme mechanism. The code and its applicable scheme identify the financial term; a receiver SHALL NOT accept a condition it cannot interpret or honor. A valid but unfamiliar open-code value is not by itself an XSD enumeration failure.

| costType | Proposed meaning |
|---|---|
| `insurance` | Insurance premium or charge associated with fulfillment or transit. |
| `insuranceCoverage` | Required insured/coverage amount; an obligation or coverage value, not itself an insurance premium or assessed charge. |
| `copyrightFee` | Fee related to applicable copyright clearance or licensed reproduction. |
| `VAT` | Value-added tax applicable to the service or charge. |
| `baseFee` | Base charge for the relevant service before separately identified additional amounts. |
| `packaging` | Charge for packaging materials or services. |
| `shipping` | Charge for transport or delivery. |
| `serviceFee` | Service-related fee; the example uses this for the supplier's proposed lending charge. |
| `pageOverageFee` | Charge for pages exceeding an included allowance; the calculation basis and whether a value is a rate or total must be unambiguous. |
| `tax` | A tax other than a separately identified VAT charge; a tax SHALL NOT be counted twice simply because both `VAT` and `tax` are available. |

A condition can express a proposed charge or a required monetary value such as insurance coverage. An implementation SHALL NOT add an `insuranceCoverage` value to assessed charges or payable totals merely because it is represented using a monetary datatype. Detailed treatment of totals, taxes, rates, and distinctions between `baseFee` and `serviceFee` will be specified with Financial Tags. Amount representation and optional value structures for other financial terms remain subject to schema agreement; payment methods, maximum authorizations, and rate-based terms should not be forced into an ambiguous flat-charge shape.

Lost-book and damage charges belong to the financial transaction model. They are not proposed conditional cost types: an assessment for loss or damage arises from a subsequent financial event, not from an offer to fulfill a request. A lending agreement may specify handling, insurance or return obligations without becoming a pre-assessed lost-book or damage charge.

### 6.3 Separation of financial conditions from financial transactions

`financialConditions` SHALL represent proposed or agreed terms, not financial transaction records. The `financialInfo` structure represents financial events such as assessment, invoicing, adjustments, payment and settlement. An acceptance does not itself indicate an assessment, invoice or payment, and SHALL NOT be interpreted as a financial transaction instruction unless a separately defined operation authorizes that event.

| Business concept | Example | Representation |
|---|---|---|
| Original maximum authorization | USD 25.01 | Existing `billingInfo/maximumCosts` during transition; future condition representation to be specified. |
| Proposed charge | USD 30.00 | Financial condition in the proposal. |
| Agreed charge | USD 28.00 | Financial condition in the accepted proposal. |
| Assessed charge | USD 28.00 | Subsequent financial transaction in the financial framework. |

The same amount may legitimately appear in a condition and a later financial transaction: the records represent different events. A condition SHALL be self-contained for interpretation and SHALL NOT depend on an invoice, assessed charge, or existing financial line item. The financial transaction model may associate an obligation with the accepted condition set for reconciliation when needed; it does not replace the condition.

An acceptance above the original maximum authorizes the specific accepted terms, subject to the requesting agency's authority. It SHALL NOT overwrite the original authorization or imply permission for unrelated charges. Taxes, variable charges, exceeded agreed amounts, and currency conversion will be coordinated with the financial revision. 

### 6.4 Proposed placement and common structure

| Element | Occurence | Notes |
|---|---|---|
| `conditionSetId` | Mandatory, non-repeatable. | Non-blank. |
| `previousConditionSetId` | Optional, non-repeatable. Mandatory when submitting a counterproposal; omitted from the initial proposal. | Required for a counterproposal or replacement linked to the preceding offer. |
| `proposalExpiresAt` | Mandatory, non-repeatable. | Required UTC date/time for each proposal or counterproposal. |
| `lendingConditions` | Optional, non-repeatable. Mandatory when submitting a counterproposal; omitted from the initial proposal. | Contains one or more `loanCondition` elements using the open-code vocabulary when present. |
| `financialConditions` | Optional, non-repeatable. Mandatory when submitting a counterproposal; omitted from the initial proposal. | Contains one or more proposed financial terms when present; cost categories use the open `costType` vocabulary described in Section 6.2.1. |
| `extensions` | Optional, non-repeatable. Mandatory when submitting a counterproposal; omitted from the initial proposal. | Existing `type_extensions`; last element. |

The `conditionInfo` structure is available in `request`, `supplyingAgencyMessage` and `requestingAgencyMessage`. In each agency message, an optional, mutually exclusive choice permits either a complete `conditionInfo` or a direct `conditionSetId` element identifying the proposal to which the decision applies, or neither. The initial `request` permits only optional `conditionInfo`. The global `conditionSetId` element uses `type_conditionSetId` and is reused within `conditionInfo` and directly in both agency messages. Its value SHALL be non-blank. There is no separate response wrapper. An empty `conditionInfo` or blank `conditionSetId` SHALL NOT be sent as a substitute for omission. Rules in Section 7 establish when the optional schema elements are required or prohibited for particular message semantics. The message-level `extensions` remains last, and the condition-level extension point must not authorize modification of the core fields.

Initial conditions stating a requester's standing requirements may continue to use existing request structures, such as `billingInfo/maximumCosts`. A requesting agency MAY also include a complete, identifiable condition set with a mandatory expiry in an initial `request`. The supplier may accept, reject, or counterpropose; no subsequent supplier-originated proposal is required merely to confirm that the requester initiated negotiation. The first supplier response follows the decision/status combinations in Section 7.1.

### 6.5 Deprecated Elements

The following elements have been removed from the standard in favor of the new conditional workflow.

| Section | Element | Notes |
| serviceInfo| loanCondition | use conditionInfo/lendingConditions/LoanCondition for each condition|
| retryInfo| loanCondition | use conditionInfo/lendingConditions/LoanCondition for each condition |
| retryInfo| offeredCosts | use conditionInfo/financialConditions/financialCondition/CostType for each condition |
| deliveryInfo| loanCondition | use conditionInfo/lendingConditions/LoanCondition for each condition |
| deliveryInfo| deliveryCosts | use conditionInfo/financialConditions/financialCondition/CostType for each condition |

The `maximumCosts` element represents the requesting agency's initial authorization for the total cost of the transaction. Financial charges that do not exceed maximumCosts SHALL NOT, solely on the basis of cost, require conditional negotiation. Where the anticipated total cost exceeds maximumCosts, the supplying agency SHALL obtain agreement through the conditional negotiation workflow before proceeding with dependent fulfillment. Acceptance of financial conditions exceeding `maximumCosts` constitutes authorization for those specific agreed charges and SHALL NOT be interpreted as authorization for unrelated or additional charges.

Where `maximumCosts` is omitted, the established lending and financial terms applicable between the participating agencies SHALL apply. In the absence of established financial terms, omission of `maximumCosts` SHALL indicate that no charges for fulfillment have been authorized by the requesting agency. Any proposed charges outside these established terms SHALL require acceptance through the conditional negotiation workflow.

## 7. Message and action semantics

### 7.0 Ordinary messages versus conditional messages

Existing message types, status values, actions, and confirmations remain usable without a conditional negotiation. Ordinary fulfillment messages SHALL omit negotiation-specific `conditionInfo` and the direct `conditionSetId` reference; the existing transaction identifiers establish correlation. Conditional states or actions are not used simply to confirm established network terms. A supplier may send an ordinary `WillSupply` response after determining that no new agreement is necessary.

When an agency initiates a proposal or counterproposal, the corresponding complete `conditionInfo` is required. When an agency explicitly accepts, rejects, or withdraws a proposal, the agency message must include a direct `conditionSetId` identifying the proposal. The requester action or supplier reason for the message communicates the decision; no duplicate decision element is defined. A proposal or counterproposal SHALL NOT also carry a direct message-level `conditionSetId`; its identifier is contained within `conditionInfo`. An acceptance, rejection or withdrawal SHALL NOT also carry `conditionInfo`. These requirements apply even though both alternatives are optional at the schema level. A `ConditionsPending` status that newly announces a proposal requires the proposed terms; a status inquiry response that merely reports an already outstanding proposal is a distinct case and must not create a new proposal.

### 7.1 Conditional vocabulary

| Code list | Additions |
|---|---|
| Status (closed) | `ConditionsPending`, `CounterConditionsPending` |
| Action (closed) | `AcceptConditions`, `RejectConditions`, `CounterProposal`, `WithdrawConditions` |
| Reason for message (closed) | `ConditionsAccepted`, `ConditionsRejected`, `CounterProposal`, `ConditionsWithdrawn` |
| Reason unfilled (open) | `ConditionsRejected`, `ConditionsExpired` (provisional standardized codes) |
| Loan condition (open) | Existing standardized values and applicable additional schemes; proposed vocabulary additions in Section 6.1.1. |
| Cost type (open; initial standardized conditional examples) | `insurance`, `insuranceCoverage`, `copyrightFee`, `VAT`, `baseFee`, `packaging`, `shipping`, `serviceFee`, `pageOverageFee`, `tax` |

The six existing closed `reasonForMessage` values are retained. Their meanings and the four proposed additions are:

| Reason for message | Meaning |
|---|---|
| `RequestResponse` | Response to an incoming request; only the first supplier message in response to that request may use this reason. |
| `StatusRequestResponse` | Response to a requester `StatusRequest`. |
| `RenewResponse` | Response to a requester `Renew` action. |
| `CancelResponse` | Response to a requester `Cancel` action. |
| `StatusChange` | Supplier-initiated notification of a transaction status change. |
| `Notification` | Other message from the supplier to the requester. |
| `ConditionsAccepted` | Supplier accepts the requester's outstanding condition set. |
| `ConditionsRejected` | Supplier rejects the requester's outstanding condition set, terminating negotiation. |
| `CounterProposal` | Supplier proposes a new, complete condition set in response to a requester proposal. |
| `ConditionsWithdrawn` | Supplier withdraws its own outstanding proposal. |

An initial supplier-originated proposal can use `RequestResponse` in the first response or `StatusChange` for a later supplier-initiated transition to `ConditionsPending`. No separate ConditionsProposed reason is required. If the initial request itself contains a condition set, use the following first supplier response conventions. The first message restriction on `RequestResponse` does not require every first response to use it when another reason explicitly conveys the decision.

| Supplier response to initial requester proposal | reasonForMessage | Reported status | Conditional data |
|---|---|---|---|
| Accept and commit | `ConditionsAccepted` | `WillSupply` | Direct `conditionSetId` identifying accepted set |
| Reject | `ConditionsRejected` | `Unfilled` | Direct `conditionSetId` identifying rejected set; `reasonUnfilled=ConditionsRejected` |
| Counterpropose | `CounterProposal` | `ConditionsPending` | Complete replacement `conditionInfo` referencing prior set |
| Require more time to decide | `RequestResponse` | `CounterConditionsPending` | Existing outstanding initial proposal remains in effect; no new proposal generated |

The pending state is not mandatory when an immediate decision is possible. A later `StatusRequestResponse` reports the current transaction state and SHALL NOT itself establish an agreement. The requester continues to use `action`, the supplier `reasonForMessage` and `statusInfo`.

Do not place `reasonUnfilled` inside `statusInfo`: in the baseline XSD it belongs to `messageInfo`. Existing mandatory elements, including `statusInfo/lastChange` and `messageInfo/reasonForMessage`, remain required.

### 7.2 Requester decisions

The requester SHALL identify the outstanding proposal when accepting, rejecting or withdrawing it. The following direct message-level reference is illustrative. The `conditionSetId` identifies the exact set; the action identifies the decision. The supplier uses the same element with its reason for the message. No separate response wrapper or decision field is needed. Acceptance SHALL originate from the recognized recipient of the proposal in its capacity as the requesting or supplying agency assuming the obligations. A broker MAY relay that agency’s decision but SHALL NOT accept conditions on its behalf, including through independent broker-side automation. The same relay-only rule applies to rejection, counterproposal and withdrawal. These decisions SHALL originate from the authorized agency, not an intermediary acting on another agency’s behalf.

```xml
<conditionSetId xmlns="http://illtransactions.org/2013/iso18626">TXN-123456-001</conditionSetId>
```

Use `AcceptConditions` or `RejectConditions` with the same direct proposal identifier; use `WithdrawConditions` only to retract the requester’s own outstanding proposal. For a `CounterProposal`, use `conditionInfo` with a new set identifier and the prior set identifier, rather than a direct `conditionSetId` decision reference. An optional explanatory note may support staff review; it SHALL NOT replace structured decisions or terms.

### 7.3 Supplier decisions

The supplier responds using the existing supplying-agency message and a direct `conditionSetId` or a new `conditionInfo` proposal, as applicable. It uses `ConditionsAccepted`, `ConditionsRejected`, `CounterProposal` or `ConditionsWithdrawn` for its own negotiation actions. A requester rejection results in a supplier report of `Unfilled` with `reasonUnfilled=ConditionsRejected`; it does not imply a separate supplier rejection action. The supplier's `statusInfo` communicates the resulting fulfillment status. A valid acceptance of a requester proposal identifies that specific set and originates from the supplying agency assuming the obligations. A broker may relay the decision but SHALL NOT originate it on that agency’s behalf. A supplier that issues a new counterproposal identifies the preceding proposal and reports `ConditionsPending` when agreement from the requester is outstanding.

Rejection SHALL terminate negotiation, and the supplier SHALL report `Unfilled` with `reasonUnfilled=ConditionsRejected`. A party that wishes to offer alternative terms SHALL issue a counterproposal rather than a rejection. A valid counterproposal supersedes the current proposal, not the negotiation. A rejected or expired negotiation cannot be reopened by a counterproposal; a subsequent attempt follows the existing retry or new-request procedure as applicable. Once agreed, conditions cannot be renegotiated: changed agreed terms require a retry.

#### 7.3.1 Withdrawal

An agency MAY withdraw an outstanding proposal that it issued, by communicating `WithdrawConditions` (requester) or `ConditionsWithdrawn` (supplier), with a direct `conditionSetId` referencing that proposal. Withdrawal SHALL NOT retract the other agency's proposal or an accepted agreement. Once effective, withdrawal terminates that proposal, and it can no longer be accepted. Withdrawal terminates negotiation. Before dispatch, the supplier SHALL report `Unfilled`; any subsequent attempt on new terms requires the existing retry procedure. `ConditionsWithdrawn` is a candidate standardized `reasonUnfilled` to distinguish withdrawal from rejection and expiration; final error and non-fulfillment vocabulary review remains separate. Where material has already shipped despite effective withdrawal, use the existing `Recalled` status and return workflow (Section 5.2). The supplying agency is authoritative for ordering competing events.

### 7.4 Confirmation versus acceptance

ISO 18626 message confirmations acknowledge the outcome of message processing. They do not automatically accept conditions, consent to costs, or commit to supply. A condition decision is carried by the explicit business-level action/response. A successful confirmation of the receipt of a requester counterproposal, for example, does not indicate agreement to its terms.

Messages and confirmations remain asynchronous. Implementations SHALL avoid contradictory acceptance and rejection outcomes, and duplicate requests SHALL NOT trigger repeat assessment, fulfillment, or other side effects.

## 8. Extensions to conditional negotiation

### 8.1 Purpose and processing

`conditionInfo` SHALL support the existing optional `extensions` container defined in the extension framework. The core negotiation mechanism, identifiers, expiry and states SHALL NOT be replaced by extension-specific equivalents.

Extension payloads may convey specialized restrictions, obligations, permissions, or contextual details that require structured data or processing beyond the existing core element semantics. Additional open-code schemes are appropriate when a defined code alone conveys the obligation. Extension authorities define their namespace, payload root, version, vocabulary, validation rules, and semantics. Receivers identify an extension by its expanded name and `extensionVersion`, and interpret it according to its declared `processingLevel`.

An extension that imposes a binding condition or is necessary to determine whether a proposal can be accepted SHALL use `mustUnderstand`. An optional extension whose meaning is only advisory may use `bestEffort` or `ignore` as defined in the extension framework. An advisory extension SHALL NOT conceal a binding obligation or affect the interpretation of an accepted core term when ignored.

Technical understanding of an extension does not establish business acceptance. A receiver may validate and fully understand a binding restriction but be unable or unwilling to comply with it. The receiver may reject the set or issue a legitimate alternative proposal. It SHALL NOT silently remove a binding restriction or interpret failure to understand it as permission to fulfill. Where the extension framework requires rejection of an unsupported mandatory extension message, the corresponding protocol error is distinct from a business rejection of understood terms.

### 8.2 Cultural protocols and Local Contexts

Indigenous communities, Nations and other relevant cultural authorities frequently maintain their own vocabularies, access protocols and requirements for culturally significant resources. These terms are not interchangeable with standard open or closed codes, but carry with them community-specific meaning and relational significance. The core standard does not attempt to impose a single taxonomy of Indigenous cultural knowledge, determine who is authorized to interpret a protocol, or translate culturally specific terms into generic restrictions. Rather, it provides access to participate when a community wishes to share their materials. 

The core open code `CulturalProtocolsRequired` signals that applicable cultural protocols must be observed. It does not identify a particular community, taxonomy, authorization process, or permission. The receiving agency SHALL NOT accept the condition unless it can identify, understand, and comply with the relevant requirements. An established agreement may already provide that information; otherwise, it must be communicated or made available through an appropriately governed reference or extension before acceptance. An extension providing binding requirements SHALL use `mustUnderstand`.

An extension can convey protocol identifiers and machine-processable requirements under the stewardship of the relevant community or authorized institution. Distinct authorities may publish different expanded names, version identifiers and controlled vocabularies. The supplying agency's ability to lend a resource does not, by itself, establish authority to disclose it, negotiate a cultural requirement, or waive that requirement. The relevant cultural authority determines who may seek authorization and what evidence is required. The requesting agency or the supplying agency MAY pursue that authorization, in accordance with the applicable community-governed procedure; an authorization may also already exist. The supplying agency SHALL establish that any requisite authorization has been obtained and applies to the proposed supply or access before fulfillment. The requesting agency is responsible for understanding and honoring the conditions that apply to it. The actual authorization process is outside the scope of this conditional negotiation framework.

A requesting agency that already holds an applicable project identifier (for example, a Local Contexts Hub project identifier) may use that identifier as a reference when seeking community authorization, even before sending an interlibrary loan request. The project identifier associates the request with the relevant project and its community-governed context. A project identifier is a means of correlation, not evidence of permission; the relevant authority determines whether additional resource, intended-use or other references are needed. Where an authorization has already been obtained, its approved reference or evidence may be communicated through an appropriate extension, subject to the authority's disclosure rules. This does not imply that authorization for one resource, use, requester, or supplier is transferable to another. The core framework does not prescribe the authorization evidence format or a new mandatory field.

[Local Contexts](https://localcontexts.org/) offers a practical example of an externally governed framework that could be referenced using such an extension. Its Traditional Knowledge (TK) and Biocultural (BC) Labels communicate community-specific protocols and responsibilities; communities can customize Labels and associate them with projects. The Local Contexts Hub provides project identifiers and an API for retrieving associated information, subject to access and sharing arrangements. Institutional or researcher Notices identify Indigenous interests but do not replace community-issued Labels or community authorization. See [About the Labels](https://localcontexts.org/labels/about-the-labels/), [Working with Labels](https://localcontexts.org/support/working-with-labels/) and the [API implementation guide](https://localcontexts.org/support/api-guide/v2/).

ISO 18626 does not define or govern the Local Contexts vocabulary, assign Labels, or determine the meaning of a community's customized Label. Any Local Contexts integration profile, including its namespace, payload schema, versioning, and permitted usage, must be developed with the relevant authorities and communities. A Label or Notice is not automatically a machine-enforceable prohibition or authorization; the extension must distinguish binding obligations from descriptive or advisory information and respect community-defined semantics and practices.

The following hypothetical Local Contexts reference extension uses a reserved example.org namespace and deliberately fictional identifiers; it is not an existing Local Contexts XML schema or an endorsed integration. The project and Label references illustrate the kind of information that a jointly developed extension could carry. No real community or Label is identified.

```xml
<conditionInfo xmlns="http://illtransactions.org/2013/iso18626">
    <conditionSetId>CULT-TXN-001</conditionSetId>
    <proposalExpiresAt>2027-01-12T17:00:00Z</proposalExpiresAt>
    <lendingConditions>
        <loanCondition>CulturalProtocolsRequired</loanCondition>
    </lendingConditions>
    <extensions>
        <extension>
            <processingLevel>mustUnderstand</processingLevel>
            <extensionVersion>1.0</extensionVersion>
            <lc:culturalProtocolReference
                xmlns:lc="https://example.org/illustrative/local-contexts-extension">
                <lc:projectIdentifier>00000000-0000-4000-8000-000000000001</lc:projectIdentifier>
                <lc:labelIdentifier>DEMO-LABEL-01</lc:labelIdentifier>
            </lc:culturalProtocolReference>
        </extension>
    </extensions>
</conditionInfo>
```

In this illustration, the supplying agency first communicates the applicable protocol references. The requesting agency must understand its obligations and decide whether it can honor them. Neither the code, the reference, nor acceptance alone grants any independent authorization required by the community. Either agency may pursue the required authorization under the relevant community’s procedures; the supplying agency must establish that the requisite authorization is in place before supply. The example does not represent a request for, a record of, or evidence of authorization. The extension profile must identify the exact referenced terms at the time of acceptance, without freezing or overriding community governance: authoritative updates must be handled under the community's applicable rules and any necessary new agreement. If the references cannot be resolved or the binding terms cannot be understood, acceptance SHALL NOT occur. The extension version identifies the payload specification, not the version of the referenced cultural protocol.

The relevant authority determines whether a requirement may be negotiated or waived, and what proof of authorization is acceptable. Agencies SHALL preserve applicable non-negotiable requirements in a counterproposal or reject the set rather than presume that such requirements can be relaxed. Agreement to lending conditions is distinct from authorization to supply. If required authorization is refused or cannot be obtained, the supplying agency SHALL NOT fulfill the request or permit governed access; the supplier reports non-fulfillment through the applicable protocol procedure. The timing and mechanics of the authority’s decision are governed externally; this protocol does not introduce a cultural authorization message, action, or status. It simply refers the requester or supplier to the community responsible for access.

Implementations SHOULD minimize disclosure of culturally sensitive information. Where an approved reference or opaque identifier suffices, avoid transmitting restricted knowledge, detailed cultural classifications, or personal identities. Brokers must preserve the applicable protocol identifiers and terms without broadening access. Preservation, authorization, and any restrictions on disclosure must be reconciled through the extension's governed exchange model.

### 8.3 Scope and preservation

An extension inside a condition set is scoped to that set, including its proposing authority and version. Extensions placed in other structures, such as `statusInfo`, have the scope of their enclosing structure and do not by themselves alter agreed conditions (see Section 9.1). A party accepting the set accepts applicable binding extension requirements together with its core terms. A change to a binding extension before acceptance requires a valid counterproposal with a new identifier; an accepted condition set cannot be changed and changed terms require a retry. Repeated or translated terms SHALL retain their association with the original authority and set.

When an extension defines restrictions that survive negotiation, its specification SHALL identify how to communicate and enforce the accepted restriction during fulfillment, including applicable extension placement. Unmodified forwarding by a broker does not establish understanding, acceptance, or authorization.

## 9. Accepted terms and fulfillment

The supplier SHALL preserve the accepted set and any conditions affecting shipment, use or delivery, and the requester SHALL enforce the obligations within its responsibility. Applicable lending restrictions SHALL be provided in the fulfillment message using existing structured fields or governed extensions; optional notes may supplement but not silently redefine them.

```xml
<deliveryInfo xmlns="http://illtransactions.org/2013/iso18626">
    <dateSent>2027-01-13T13:00:00Z</dateSent>
    <loanCondition>LibraryUseOnly</loanCondition>
    <loanCondition>NoRenewal</loanCondition>
    <serviceType>Loan</serviceType>
</deliveryInfo>
```

Accepting a proposal does not authorize departure from independent legal, licensing, cultural or institutional obligations. Where cultural authorization is required for supply, the supplying agency must establish before fulfillment that appropriate authorization has been obtained, independently of conditional acceptance and regardless of which agency pursued it (see Section 8.2). It does not guarantee fulfillment if circumstances subsequently prevent it. An accepted condition set is immutable and non-negotiable. Changed terms require a retry; neither party may unilaterally or bilaterally modify the accepted set within that negotiation. The parties SHALL retain the accepted condition set as part of the supplier transaction record and SHALL honor its applicable terms throughout the transaction lifecycle. Subsequent fulfillment messages use the existing transaction identifiers to associate the message with the agreement; this framework introduces no separate agreed condition set identifier or fulfillment reference. Neither the negotiation identifier nor the full condition set needs to be retransmitted solely to identify the agreement during ordinary fulfillment. Where applicable, evidence or information required by the agreed terms may be communicated using the relevant existing message structures or extensions.

### 9.1 Post-agreement status reporting and outstanding fulfillment prerequisites

The negotiation of conditions and the reporting of transaction progress are separate concerns. A condition set defines the terms that the agencies must agree to. Once agreement has been established, external prerequisites may still need to be satisfied before the resource can be supplied. Obtaining cultural authorization, copyright clearance or insurance coverage are examples. These external processes do not, by themselves, reopen negotiation or require a dedicated core transaction status.

| Protocol mechanism | Purpose |
|---|---|
| `conditionInfo` and the direct `conditionSetId` decision reference | Propose terms and communicate agreement or rejection. |
| `statusInfo` (supplier message structure) | Report the authoritative transaction status and existing applicable status data; section-level extensions may communicate progress on particular fulfillment prerequisites. |
| `StatusRequest` (requester action) | Request a current transaction status update, including applicable progress information. |
| `StatusRequestResponse` (supplier reason for message) | Identify the supplier's response to the status inquiry. |

Once the required conditions have been accepted, the supplier MAY report `WillSupply` without first reporting `ExpectToSupply`, if it can legitimately undertake fulfillment subject to the outstanding independent prerequisites. `WillSupply` SHALL NOT establish that an independent authorization has been granted or permit premature supply. It SHALL NOT be used merely to indicate that the supplier is considering whether it might supply. A supplier SHALL NOT initiate fulfillment or permit governed access until all necessary prerequisites have been satisfied. If a required authorization is denied or cannot be obtained, the supplier reports `Unfilled` using the applicable non-fulfillment reason. Exact additional non-fulfillment codes, if required, will be addressed in the error-handling revision.

#### 9.1.1 Illustrative cultural authorization status extension

After a requester accepts a proposal containing `CulturalProtocolsRequired`, the supplier may be able to undertake fulfillment while the relevant cultural authority's authorization is still pending. The existing `extensions` container within `statusInfo` can carry specific progress information without conflating it with the original binding cultural-protocol extension in `conditionInfo`.

The following hypothetical extension uses the same reserved namespace and fictional project identifier as Section 8.2. It conveys a pending external authorization as supplementary progress information; it is not a request for cultural authorization, proof of authorization, or an implementation specification endorsed by Local Contexts.

```xml
<statusInfo xmlns="http://illtransactions.org/2013/iso18626">
    <status>WillSupply</status>
    <lastChange>2027-01-11T15:00:00Z</lastChange>
    <extensions>
        <extension>
            <processingLevel>bestEffort</processingLevel>
            <extensionVersion>1.0</extensionVersion>
            <lc:culturalAuthorizationStatus
                xmlns:lc="https://example.org/illustrative/local-contexts-extension">
                <lc:projectIdentifier>00000000-0000-4000-8000-000000000001</lc:projectIdentifier>
                <lc:authorizationStatus>Pending</lc:authorizationStatus>
            </lc:culturalAuthorizationStatus>
        </extension>
    </extensions>
</statusInfo>
```

A requester may subsequently send the following action in a `requestingAgencyMessage`, with the existing transaction identifiers in its header:

```xml
<action xmlns="http://illtransactions.org/2013/iso18626">StatusRequest</action>
```

The supplier responds in a `supplyingAgencyMessage` using the existing `reasonForMessage` value:

```xml
<messageInfo xmlns="http://illtransactions.org/2013/iso18626">
    <reasonForMessage>StatusRequestResponse</reasonForMessage>
</messageInfo>
```

The response includes the current `statusInfo` and, when applicable and permitted, updated authorization progress. An update to the external progress information is not necessarily a change to the core transaction status; the existing rules for `lastChange` continue to apply. The supplier may also send a spontaneous status update under the existing message rules. A status inquiry or response does not constitute acceptance, authorization, a new proposal, or an extension of any proposal deadline.

In this example `bestEffort` is appropriate only because the pending authorization report supplements the already understood commitment and binding terms. If a receiver must understand the extension to interpret or act safely on the message, it SHALL use `mustUnderstand`; an advisory extension SHALL NOT hide a binding condition or change the core status semantics. Regardless of the processing level of a progress extension, the supplying agency retains its independent responsibility to ensure authorization before supply. An extension reporting progress SHALL NOT alter the accepted condition set, communicate a new condition, or waive an applicable cultural requirement. Extensions and subsequent status updates SHALL respect the applicable cultural authority's disclosure rules.

This pattern may be reused for other independently governed fulfillment prerequisites without adding specialized transaction states or actions to the standard.

## 10. Examples of negotiation flows

The following are XML fragments, not complete protocol messages. They use a default core namespace so element names are qualified. An actual message requires the existing envelope, headers, required sibling elements and the correct XSD sequence. The examples assume one outstanding offer, distinct proposal IDs and deadlines that have not passed. Monetary amounts are illustrative.

### 10.1 Supplier proposal (USD 30.00)

The requester originally authorizes a maximum of USD 25.01. The supplier proposes library-only use, no renewal and a charge of USD 30.00.

```xml
<conditionInfo xmlns="http://illtransactions.org/2013/iso18626">
    <conditionSetId>TXN-123456-001</conditionSetId>
    <proposalExpiresAt>2027-01-12T17:00:00Z</proposalExpiresAt>
    <lendingConditions>
        <loanCondition>LibraryUseOnly</loanCondition>
        <loanCondition>NoRenewal</loanCondition>
    </lendingConditions>
    <financialConditions>
        <financialCondition>
            <costType>serviceFee</costType>
            <amount>
                <currencyCode>USD</currencyCode>
                <monetaryValue>30.00</monetaryValue>
            </amount>
        </financialCondition>
    </financialConditions>
</conditionInfo>
```

The supplying agency reports `ConditionsPending`. The message confirmation only acknowledges message processing.

### 10.2 Acceptance

| Agency | Message content | Resulting supplier status |
|---|---|---|
| Requester | `AcceptConditions`, response identifies `TXN-123456-001`. | Previously `ConditionsPending`; waits for supplier processing. |
| Supplier | Agreed set recorded; supplier commits to fulfillment. | `WillSupply` |
| Supplier | Fulfillment with accepted restrictions. | Existing fulfillment status, e.g. `Loaned`. |

The agreement is USD 30.00 and both lending restrictions. Later assessment and settlement are separate financial events.

### 10.3 Rejection

In an alternative path, the requester responds with `RejectConditions` and identifies `TXN-123456-001`. The supplier closes negotiation and reports:

```xml
<messageInfo xmlns="http://illtransactions.org/2013/iso18626">
    <reasonForMessage>StatusChange</reasonForMessage>
    <reasonUnfilled>ConditionsRejected</reasonUnfilled>
</messageInfo>
```

```xml
<statusInfo xmlns="http://illtransactions.org/2013/iso18626">
    <status>Unfilled</status>
    <lastChange>2027-01-11T15:30:00Z</lastChange>
</statusInfo>
```

The transaction with that supplier ends; the requester may proceed to another supplier using its existing rota rules.

### 10.4 Counterproposal

In a third, mutually exclusive path, the requester is willing to comply with both lending restrictions but proposes USD 25.01 instead of USD 30.00. The requester sends action `CounterProposal` together with a complete replacement set:

```xml
<conditionInfo xmlns="http://illtransactions.org/2013/iso18626">
    <conditionSetId>TXN-123456-002</conditionSetId>
    <previousConditionSetId>TXN-123456-001</previousConditionSetId>
    <proposalExpiresAt>2027-01-12T17:00:00Z</proposalExpiresAt>
    <lendingConditions>
        <loanCondition>LibraryUseOnly</loanCondition>
        <loanCondition>NoRenewal</loanCondition>
    </lendingConditions>
    <financialConditions>
        <financialCondition>
            <costType>serviceFee</costType>
            <amount>
                <currencyCode>USD</currencyCode>
                <monetaryValue>25.01</monetaryValue>
            </amount>
        </financialCondition>
    </financialConditions>
</conditionInfo>
```

After recognizing the counterproposal, the supplier reports `CounterConditionsPending` if its decision is outstanding. The supplier may respond with the following agreement, together with `ConditionsAccepted` and the resulting status `WillSupply`, if it commits to fulfillment:

```xml
<conditionSetId xmlns="http://illtransactions.org/2013/iso18626">TXN-123456-002</conditionSetId>
```

The accepted charge is USD 25.01 and the restrictions remain unchanged. `TXN-123456-001` cannot subsequently be accepted. Alternatively, the supplier may issue `TXN-123456-003` referring to `TXN-123456-002`, restore `ConditionsPending`, and await the requester decision. No new resource-sharing request identifier is needed.

### 10.5 Expiration and replay

If the deadline of the currently outstanding `TXN-123456-001` is reached without acceptance or a valid superseding proposal, the supplying agency SHALL close the negotiation:

```xml
<messageInfo xmlns="http://illtransactions.org/2013/iso18626">
    <reasonForMessage>StatusChange</reasonForMessage>
    <reasonUnfilled>ConditionsExpired</reasonUnfilled>
</messageInfo>
```

```xml
<statusInfo xmlns="http://illtransactions.org/2013/iso18626">
    <status>Unfilled</status>
    <lastChange>2027-01-12T17:00:00Z</lastChange>
</statusInfo>
```

The same outcome applies if a requester counterproposal is outstanding when its own deadline is reached. No late acceptance or counterproposal may reopen the expired negotiation.

By contrast, if `TXN-123456-002` validly supersedes `TXN-123456-001` before its expiry, the original deadline has no effect on the active condition set. For example, if the replacement expires on 13 January rather than 12 January, the negotiation may continue to its new deadline and through further valid counterproposal generations. There is no negotiation-wide timer.

A delayed duplicate of an earlier valid acceptance SHALL be correlated with the prior recorded outcome, not treated as a new acceptance or as permission to charge again.

### 10.6 Unconditional loan within a reciprocal resource-sharing group

Two institutions participate in a self-contained reciprocal lending group with established delivery and loan practices and no lending conditions or additional charges between them. The item is available for ordinary loan. Neither agency needs to seek a new agreement. Absence of a maximum cost in this example is not a general indication of zero price; the no-charge arrangement is established by the group's agreement.

Two ordinary (unconditional) transaction flows are supported. Each confirmation acknowledges the preceding protocol message, not a conditional agreement.

**Flow 1 — with ExpectToSupply:** after the request and its confirmation, the supplier sends an `ExpectToSupply` message using `RequestResponse` if this is its first supplying-agency response. The requester acknowledges that message. When evaluation is complete, the supplier sends `WillSupply` with `StatusChange`, followed by the requester confirmation. The remaining loan, receipt, return and completion messages follow the same sequence as in Flow 2. This adds two messages to the twelve-message sequence below; no conditional negotiation structures are required.

**Flow 2 — direct WillSupply without ExpectToSupply:** the supplier commits in its first supplying-agency response, using `RequestResponse`. The following twelve-message sequence and complete XML examples illustrate this flow.

| Step | Agency and message | Business meaning |
|---|---|---|
| 1 | Requester — `request` | Requests an ordinary loan. |
| 2 | Supplier — `requestConfirmation` | Acknowledges receipt/processing. |
| 3 | Supplier — `supplyingAgencyMessage` / `WillSupply` | Commits to ordinary fulfillment. |
| 4 | Requester — `supplyingAgencyMessageConfirmation` | Acknowledges message. |
| 5 | Supplier — `supplyingAgencyMessage` / `Loaned` | Dispatches the resource. |
| 6 | Requester — `supplyingAgencyMessageConfirmation` | Acknowledges message. |
| 7 | Requester — `requestingAgencyMessage` / `Received` | Reports receipt of the item. |
| 8 | Supplier — `requestingAgencyMessageConfirmation` | Acknowledges message. |
| 9 | Requester — `requestingAgencyMessage` / `ShippedReturn` | Reports dispatch of return. |
| 10 | Supplier — `requestingAgencyMessageConfirmation` | Acknowledges message. |
| 11 | Supplier — `supplyingAgencyMessage` / `LoanCompleted` | Reports completed loan. |
| 12 | Requester — `supplyingAgencyMessageConfirmation` | Acknowledges message. |

**Example 1 — Initial request**

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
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
      <timestamp>2027-01-11T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-UNCOND-001</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Illustrative loan request</title>
    </bibliographicInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
    </serviceInfo>
  </request>
</ISO18626Message>
```

**Example 2 — Supplier commitment**

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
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
      <timestamp>2027-01-11T09:05:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-UNCOND-001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-UNCOND-001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-11T09:05:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

**Example 3 — Ordinary dispatch**

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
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
      <timestamp>2027-01-12T13:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-UNCOND-001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NNU-UNCOND-001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <lastChange>2027-01-12T13:00:00Z</lastChange>
    </statusInfo>
    <deliveryInfo>
      <dateSent>2027-01-12T13:00:00Z</dateSent>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

The complete messages above use the existing XSD namespace, qualified envelope version attribute, and ordinary message fields. The envelope version value is illustrative. No `conditionInfo`, direct `conditionSetId`, pending conditional statuses or conditional decision actions occur anywhere in the sequence. The actual local routing, delivery addresses and reciprocal agreement are intentionally not prescribed by this example.

## 11. Intermediaries and network behavior

Brokers forwarding messages SHALL preserve transaction correlation, condition set identifiers, previous proposal links, proposing agency, expiration, structured terms and extension information according to the extension framework. If a network requires local identifier mappings, the correspondence to the original agency and proposal SHALL be retained without semantic change.

An intermediary SHALL NOT accept a condition set on behalf of another agency. Forwarding, routing, service orchestration, standing network arrangements or access to institutional credentials do not, by themselves or through delegated broker authority, permit the broker to originate an acceptance for that institution. The agency assuming the obligations SHALL make the acceptance decision; the broker MAY transmit that decision without changing its terms or meaning. An institution may use its own authorized decision process, including automated institutional policy. The resulting acceptance must be attributable to that institution and the exact condition set. A broker acting as the requesting or supplying party may accept obligations binding itself, provided its capacity is explicit.

The forwarded decision SHALL retain sufficient provenance to identify the accepting agency, the exact accepted condition set and the intermediary’s forwarding role. An acknowledgement by a broker or its receipt of a proposal SHALL NOT be interpreted as an institutional negotiation decision. An intermediary SHALL NOT modify terms, downgrade required extension processing, or silently extend deadlines. An intermediary SHALL NOT originate rejection, counterproposal or withdrawal on another agency’s behalf either. It MAY relay the responsible agency’s decision. Independent routing decisions are distinct from institutional negotiation decisions.

Condition negotiations SHALL remain isolated to the respective supplier transaction. When a rota moves to a new supplier, a previously agreed or rejected proposal SHALL NOT be assumed to bind the new supplier. The broker and network-to-network revision will define more detailed forwarding, authorization, provenance, and routing requirements.

## 12. Validation and error handling

The proposed XSD enforces permitted placement, number of occurrences, data types, and closed enumerations. The application SHALL validate context and state-dependent rules in addition to XSD structure. Extension validation follows the independent structural, payload and processing layers in `extensions.md`.

The following illustrate conditions to account for in the later consolidated error revision; they are not assigned final error codes here.

| Case | Required outcome |
|---|---|
| Ordinary request or agency message without conditional structures | Accept as an ordinary message if otherwise valid; lack of conditions is not an error. |
| Conditional action or new proposal notification lacking its required structured data | Reject the invalid action or proposal; do not infer acceptance. |
| Empty conditional structure | Reject the invalid proposal or response; omit the structure in ordinary messages instead. |
| Unfamiliar open-code `loanCondition` | A syntactically valid code is not automatically a structural validation failure. Resolve the code and applicable scheme; do not accept an obligation you cannot understand or honor. |
| Unfamiliar open-code `costType` | Not automatically a structural validation failure; determine the code and scheme semantics. Do not accept an obligation that cannot be understood or honored. |
| Financial-transaction-only cost category used as a proposed condition | Reject as contextually inappropriate; do not treat the assessment as a negotiable fulfillment condition. |
| Insurance coverage amount treated as an assessed charge | Invalid interpretation; keep coverage and premium/charge semantics distinct. |
| Missing or non-blank-invalid proposal ID, invalid date, malformed condition syntax | Reject invalid message or proposal as appropriate to the validation layer. |
| Proposal or counterproposal missing its expiry date/time | Reject invalid proposal. |
| Currently outstanding unresolved proposal expires | Supplier reports `Unfilled` with reason `ConditionsExpired`; no dependent fulfillment or late decision is permitted. |
| Superseded or accepted proposal reaches its former deadline | No change to the active negotiation or agreement. |
| Decision references an unknown, superseded or expired proposal | Do not establish a new agreement; report the failure. |
| Reuse of proposal ID with altered content | Detect conflict; do not apply altered terms. |
| Counterproposal missing prior ID, or incomplete/referencing wrong set | Do not replace current proposal. |
| Unauthorized proposal, acceptance, rejection or modification | Reject unauthorized action. |
| Acceptance originated by a broker acting only as intermediary | Reject the acceptance; do not establish an agreement or authorize dependent fulfillment. A broker may relay an acceptance demonstrably issued by the agency assuming the obligations. |
| Understood but unacceptable conditions | Business rejection or legitimate counterproposal; not inherently a protocol error. |
| Unsupported mandatory extension | Apply extension processing/error rules; do not accept the condition set. |
| Duplicate decision | Maintain recorded disposition; no duplicate side effects. |
| Attempt to commit to fulfillment with unresolved mandatory terms | Do not commit or fulfill; report according to applicable error model. |

Specific error types, codes, severity, correlation and diagnostic structures are deferred to the error-handling revision. Existing confirmations SHALL be used as required by the core protocol, without treating them as business acceptance.

## 13. Implementation guidance (informative)

- Derive standard conditions from item, collection, loan, delivery, licensing or other institutional policies where appropriate.
- Display the entire proposed set clearly, including charge, expiry and restrictions, before allowing a decision.
- Allow agency staff or agency-controlled authorized automated policies to decide on the terms; no particular UI is required. A broker MAY transmit the agency’s decision, but cannot independently accept conditions on its behalf.
- Prioritize work queues using the agency expected to act next. Measure waiting time separately from overall fulfillment delay.
- Preserve the accepted terms in processing views, notices, handling instructions or patron-facing restrictions where authorized.
- Display the expiry of the currently outstanding proposal and replace it when a valid new generation supersedes it. Do not implement a protocol-wide negotiation timer. Report `Unfilled` on expiry of the unresolved outstanding set; distinguish this from ordinary cancellation.
- Preserve a local audit trail of proposals, decisions, revisions and relevant authorization; do not retain or disclose unnecessary sensitive details.

## 14. Proposed XSD work and regression coverage

| Schema area | Proposed change |
|---|---|
| `type_status` | Add both conditional pending statuses. |
| `type_action` | Add the four requester negotiation actions. |
| `type_reasonForMessage` | Retain the six existing codes; add the four supplier negotiation reasons. |
| `reasonUnfilled` vocabulary | Define reasons for conditional rejection and `ConditionsExpired`, required when the outstanding unresolved proposal expires. |
| `conditionInfo` | Add optional proposal structure to the initial request and both agency message types, with identifiers, exactly one required UTC expiry date/time when present, category containers and `type_extensions`. |
| `conditionSetId` | Declare a global, non-blank proposal identifier using `type_conditionSetId`; reuse it within `conditionInfo` and directly in both agency messages. In agency messages, use an optional choice between the direct identifier and `conditionInfo`. The enclosing action or reason for message conveys the decision. |
| Lending condition types | Retain the existing open-code `loanCondition` datatype and scheme mechanism throughout the XSD. Standardize additional vocabulary through code-list review; use extensions for structured obligations beyond the element semantics. |
| Financial condition types | Provide direct financial condition representation using the open-code `costType` vocabulary and contextual semantic rules; coordinate monetary datatypes, coverage, tax and rate semantics with the financial revision. Lost-book and damage costs are not conditional values. |
| Existing fulfillment and confirmations | Preserve existing structures unless separately justified. |

Tests should cover complete ordinary fulfillment both with optional ExpectToSupply and without ExpectToSupply, conditional negotiation through all three entry paths, including discovery of new terms after initial WillSupply before fulfillment, suspension of fulfillment pending agreement, prohibition on reopening accepted terms and retroactive imposition of conditions, ordinary WillSupply without a return to negotiation, absence of any dependency on ExpectToSupply, reciprocal-network transactions, existing non-negotiated restrictions, omitted condition structures, empty condition structures rejected, conditional actions missing required data rejected, direct conditional fulfillment, acceptance, rejection, multiple rounds of counterproposals without an overall timer, missing expiry rejected, expiry of the outstanding supplier or requester proposal resulting in `Unfilled`, no effect from expiry of an accepted or superseded set, revised deadlines, duplicate deliveries and decisions, stale responses, unknown IDs, changed content under an existing ID, invalid message syntax, unknown/invalid mandatory extensions, advisory extensions, broker preservation, rejection of broker-originated acceptance on another agency’s behalf, successful forwarding of an institution-issued acceptance, and acceptance by a broker acting in its own capacity. Include structural acceptance of well-formed unfamiliar open-code loan conditions and cost types without automatic business acceptance, rejection of malformed code syntax, preservation of scheme identity through fulfillment and brokers, rejection of financial-transaction-only categories in a proposal, and erroneous aggregation of coverage into payable charges. Cultural-protocol cases should distinguish requester-obtained, supplier-obtained and pre-existing authorization, a project identifier without authorization, invalid or out-of-scope evidence, and refusal of required authorization; no dependent supply may occur without the applicable authorization. Also test a post-agreement `WillSupply` status with supplementary external prerequisite progress, a `StatusRequest` and `StatusRequestResponse` while the core status is unchanged, denial of the prerequisite resulting in `Unfilled`, appropriate processing-level selection, and prevention of premature fulfillment or alteration of the agreed condition set through a status extension. Also test initial requester proposals, sequential proposal IDs, withdrawal by the issuing agency only, rejection ending negotiation, retry instead of reopening accepted terms, absence of a redundant response wrapper or decision element, direct identifier validation, rejection of simultaneous proposal and direct reference, immediate supplier acceptance without an intermediate state, and ordinary fulfillment correlated through existing transaction identifiers without retransmitting accepted conditions. Test concurrent acceptance and withdrawal with supplier-authoritative ordering, proposer attempts to revise a set under review, and recall/ordinary return when physical material ships despite effective withdrawal. Test all four proposed outcomes of an initial requester proposal, withdrawal requiring retry, and broker relay-only authority for every negotiation decision. All complete examples should be validated when the revised XSD is available; state and authorization checks require application-level tests.

## 15. Decisions recorded and matters for review

### Agreed direction

- Core negotiation capability with `ConditionsPending` and `CounterConditionsPending`; optional in individual ordinary transactions, with no additional workflow required where no new agreement is needed.
- Do not use `ExpectToSupply` as the negotiation state. Support three negotiation entry paths: after `ExpectToSupply`, after an initial `WillSupply` before fulfillment when previously unidentified terms require a first agreement, and directly after `RequestReceived`. An accepted condition set cannot be reopened.
- Accept or reject complete sets; support bilateral counterproposals.
- Mandatory proposal expiration date/time for every proposal and counterproposal; expiry of the unresolved outstanding set requires supplier status `Unfilled` with `ConditionsExpired`. Successive counterproposals are permitted without an overall negotiation timer or a maximum number of generations.
- Separate lending conditions and financial conditions; keep `financialInfo` for subsequent financial transactions. Use open-code `loanCondition` and `costType` vocabularies; extend code schemes for additional classifications, and use extensions for structured obligations beyond existing element semantics. Lost-book and damage costs belong to financial transactions, not conditional negotiation.
- Preserve agreed terms in fulfillment and extension data through brokers. A broker SHALL NOT originate acceptance, rejection, counterproposal or withdrawal on behalf of another agency; institutional decisions may be relayed with provenance preserved. Broker routing decisions are not agency negotiation decisions.
- Add the open-code candidate `CulturalProtocolsRequired` as the core signal for cultural obligations. Support specialized condition extensions, including differing community-defined Indigenous protocol vocabularies; Local Contexts is an illustrative integration candidate, not a prescribed or endorsed implementation. Either agency may pursue cultural authorization, including requester-initiated authorization using an applicable project identifier. The supplier is responsible for ensuring that required authorization is in place before fulfillment; conditional acceptance is not such authorization.

- Use existing `statusInfo`, `StatusRequest` and `StatusRequestResponse` for post-agreement progress reporting, including section-level extensions for independent prerequisites. Do not create new cultural authorization-specific transaction states or actions. A legitimate supplier commitment may precede completion of external prerequisites, but dependent fulfillment must not occur before they are satisfied (Section 9.1).

- Allow an initial requester proposal in `request`; use sequential transactionID-00x condition set identifiers. Retain the four symmetrical negotiation actions/reasons, with a direct `conditionSetId` element and no redundant response wrapper or decision element.
- Rejection ends negotiation; a counterproposal ends only the preceding proposal. Withdrawal is available only to the issuer of its outstanding proposal. Accepted condition sets cannot be renegotiated; changed terms require a retry.
- The intermediate `CounterConditionsPending` notification is optional on immediate acceptance.
- **Expiration and concurrency (resolved):** Only the latest outstanding valid proposal governs expiry; the issuing agency cannot revise its proposal during review. A recipient may counterpropose, creating a new complete set and expiry. The supplying agency is authoritative for the effective ordering and outcome of concurrent events, with one terminal disposition per set. If withdrawal takes effect before acceptance, no fulfillment is authorized; if physical material has nevertheless shipped, use the existing `Recalled` status and ordinary return workflow. Failure to return may result in applicable replacement charges; no special conditional recall state or action is needed.

- **Withdrawal (resolved):** withdrawal terminates negotiation, reports `Unfilled` before dispatch and requires a retry for a further attempt. The post-dispatch recall case remains governed by Section 5.2.
- **Identifiers and decision references (resolved):** use `requestingAgencyRequestId` as the sequential proposal identifier prefix, scoped to the supplier transaction. Define one global `conditionSetId` element, reused in proposals and directly in agency messages for acceptance, rejection and withdrawal. The direct element and `conditionInfo` are mutually exclusive at the agency message level; omit both for ordinary fulfillment.
- **Initial requester proposals (resolved):** use the four reason/status combinations in Section 7.1; `CounterConditionsPending` includes an initial requester proposal awaiting a decision.
- **Loan conditions (working-draft vocabulary review):** omit the proposed no-relending code and narrower reproduction codes. Retain the existing `NoReproduction` code. Retain handling and transportation additions, including protective and preservation packaging. Digital-use candidates are strictly for applicable rights-holder terms, especially copyright held by the supplying library or office for archival or manuscript material.
- **Broker authority (resolved):** the broker relays, but does not originate, all four institutional negotiation decisions.
- **Fulfillment correlation (resolved):** no separate `agreedConditionSetId` or fulfillment reference is introduced. The accepted set remains associated with the supplier transaction through its existing identifiers; the accepted terms remain binding throughout its lifecycle. Revisit an explicit reference only if a later financial or broker workstream establishes a concrete interoperability requirement.

### Remaining implementation details and cross-phase work

1. Final vocabulary definitions, including the proposed `NoRenewal` value and suitably scoped digital-use terms; coordinate copyright-related use conditions with ebook lending. Financial cost definitions, maximums, coverage/rate/tax semantics and migration from current financial fields are coordinated with Financial Tags.
2. Non-fulfillment reason vocabulary for withdrawal and other error semantics in Improved Error States.
3. Evidence and provenance mechanisms for verifying relayed institutional negotiation decisions in Broker and Network-to-Network. The relay-only authority rule is agreed and not open.

These questions are intentionally visible for review. The examples and proposed syntax should be revised as decisions are made rather than being treated as adopted XSD.

## 16. Design sources

- Allen Jones, *Functional Specification: Conditional Interlibrary Loan Transactions using ISO18626:2017*, 30 July 2025 (provided working document; historical rationale).
- *Conditionals (2).docx*, accepted and declined scenario mockups (provided working document).
- WG4 design discussion and decisions communicated during this review.
- [Current extension framework](https://github.com/ISO18626-WG4/18626_v2027/blob/2--extensions/docs/extensions.md).
- [Baseline XSD on the extensions branch](https://github.com/ISO18626-WG4/18626_v2027/blob/2--extensions/ISO-18626-2027.xsd).
- ISO 18626:2021, Annex B (existing LoanCondition names), and the [ISO 18626:2021 open-code registry](https://illtransactions.org/opencode/2021/).
- [Local Contexts: About the Labels](https://localcontexts.org/labels/about-the-labels/), [Working with Labels](https://localcontexts.org/support/working-with-labels/), [API implementation guide](https://localcontexts.org/support/api-guide/v2/) and [Service Provider Implementation Guide](https://localcontexts.org/wp-content/uploads/2025/02/Integration-Partner-Guide.pdf).
