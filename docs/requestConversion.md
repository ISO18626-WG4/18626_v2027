# Request conversion

**ISO 18626:2027 — Working draft, 30 December 2026**  
**Status:** Proposed normative text; Annexes A and B are informative.  
**Companion examples:** [requestConversionMessageChains.md](requestConversionMessageChains.md).  
**Baseline:** ISO-18626-2027-transferRequest.xsd. Candidate schema changes are described in Section 8.

## 1 Scope and applicability

This section specifies the communication of alternative service, publication, format, edition, bibliographic scope, service level, delivery and payment arrangements before fulfillment. It supports two workflows: conditional negotiation within an existing transaction and a correlated Retry Request, which MAY be generated automatically.

No new message type, conversion action, conversion pending state or independent conversion timer is introduced. The existing condition negotiation, Retry, fulfillment, authentication, authorization, correlation and confirmation requirements apply. RetryAccepted is introduced as a terminal fulfillment status for a superseded attempt, as specified in Section 5.

Conversion SHALL NOT be used to retroactively change a fulfilled Copy, dispatched physical Loan, or authorized electronic Loan. The applicable corrected delivery, Undo, return, recall, lost/damaged and financial reconciliation provisions SHALL govern previously performed operations. An accepted condition set SHALL NOT be reopened or amended; changed accepted terms require a new attempt under the existing retry rules after any prior supplier commitment and obligations have been resolved.

An implementation MAY support in-transaction conversion, automated retry, manual retry or a combination of these. Support for one conversion direction SHALL NOT imply support for another. Implementations that cannot support in-transaction conversion SHALL NOT be required to redesign their internal transaction records to conform to otherwise supported resource-sharing workflows.

### 1.1 Rationale for two conversion workflows

Supporting both workflows is necessary for interoperability among implementations with different operational transaction models. Conditional negotiation resolves agreement between agencies; it does not make an application capable of performing a different service on an existing record. A protocol-valid acceptance is insufficient if either application cannot perform the resulting lifecycle.

| Existing transaction | Proposed change | Why in-transaction negotiation alone may be insufficient |
|---|---|---|
| Copy | Physical Loan | A copy record may have no circulation item, due date, renewal, recall or return processing path. The supplier and requester may both require a Loan transaction to support those responsibilities. |
| Loan | Copy | A loan record may require an item return and may not support document delivery or closure on copy fulfillment. |
| Printed Loan | Electronic Loan | A physical loan workflow may expect shipment, receipt and physical return rather than license delivery, expiry and early return. |
| Electronic Loan | Printed Loan | An electronic loan workflow may lack a physical delivery address, item accession, circulation and return processing. |
| Loan of one edition | Loan of another edition | A system may bind locate, holdings, inventory or circulation data to the original bibliographic record and be unable to substitute the alternative in place. |

Where both parties can manage the effective service using the existing ISO transaction, conditional negotiation preserves the identifiers and avoids creation of a replacement transaction. Where either party cannot do so, a correlated Retry Request permits creation of a new transaction of the appropriate type without requiring an implementation to change its internal transaction model. The protocol SHALL NOT require in-transaction conversion as a condition of supporting the underlying services individually. An agency SHALL NOT accept a conditional conversion it cannot operationally fulfill or manage. It MAY instead use the retry workflow if mutually supported.

The two workflows are alternatives, not two mandatory stages of a conversion. A retry MAY itself include a condition proposal when separate binding terms must be agreed. The reason for supporting retry is operational compatibility, not a limitation of the conditional vocabulary. Support for each approach and conversion direction SHOULD be declared in the implementer profile.

## 2 Preservation of the original request

The original Request SHALL be retained as submitted. Acceptance of alternative terms SHALL NOT modify or replace the original Request. The original requested terms, the accepted condition set where applicable, and the actual fulfillment information SHALL remain distinguishable throughout the transaction lifecycle.

| Information | Function |
|---|---|
| Original Request | Records what the requesting agency submitted, including its original bibliographic scope, requested service and resource form. |
| Accepted condition set | Establishes the agreed alternative fulfillment requirements within the existing supplier transaction. |
| Retry Request | Establishes a distinct replacement transaction with its own requested terms and identifiers, correlated to the preceding request. |
| Actual fulfillment | Records what was provided, using the effective service, actual resource/item format, applicable due date, delivery and item information. |

An implementation MAY use a single local record with preserved historical terms or multiple correlated local records. The standard SHALL NOT require the local record used for circulation or document delivery to have the same identifier as an ISO transaction. A new ISO transaction SHALL NOT of itself establish a new patron request. The method of retaining the original request and presenting the local record to staff is an implementation matter.

The supplying agency SHALL fulfill the effective agreed service rather than the originally requested service where the two differ. The requesting agency SHALL apply the lifecycle of that effective service. For a physical loan, the applicable receipt, circulation, renewal, recall, loss, damage and return workflows SHALL be supported; for an electronic loan, the electronic loan and termination requirements SHALL apply; for a copy, the copy fulfillment requirements SHALL apply.

NOTE — A copy request converted to a physical loan may require an application to create a temporary bibliographic and item record, invoke NCIP AcceptItem and manage circulation and return. A physical loan converted to an electronic copy may require document delivery rather than circulation. NCIP implementation behavior and local record creation are outside the scope of this standard. Where local bibliographic/item data are needed, the application SHOULD derive the data from the effective agreed and actually supplied resource, not an obsolete request citation.

## 3 Communication of alternative fulfillment terms

### 3.1 Proposed terms

The following elements MAY be included in conditionInfo when binding agreement to alternative fulfillment is required. A condition proposal SHALL contain substantive terms and remain subject to the existing immutable condition set, complete counterproposal and proposalExpiresAt requirements. An omitted alternative element SHALL NOT silently change an otherwise applicable requirement. An offer containing altered bibliographic scope SHALL identify the scope explicitly.

| Element | Occurrence in conditionInfo | Meaning |
|---|---|---|
| serviceType | Optional | A definite effective service, Copy or Loan. CopyOrLoan MAY continue to describe an original flexible request; it SHALL NOT be used to evade identification of the agreed service when the conversion requires a definite choice. |
| serviceLevel | Optional | The offered service level. |
| publicationType | Optional | The offered publication category, including EBook. |
| itemFormat | Optional | The offered resource format, independently of service type. |
| bibliographicInfo | Optional | Description of the offered bibliographic resource, alternate edition, item/record identifiers or copy scope. Reuses the existing structure. |
| dueDate | Optional | A proposed binding loan deadline, expressed as a UTC date/time under the existing date/time convention. |
| deliveryMethod | Optional | Proposed delivery mechanism. |
| courierName | Optional | Proposed carrier where applicable. |
| paymentMethod | Optional | Proposed payment method. |
| requestedDeliveryInfo | Optional | A proposed alternative delivery instruction, including address, when needed. |
| availableItems | Optional | Existing structured multi-unit offer, not a new conversion element. |
| lendingConditions, financialConditions, prepaymentRequired, extensions | As defined in the conditional framework | Other terms of the same complete proposal. |

These elements describe the agreed effective terms and do not change the original Request. The proposer SHALL communicate an unambiguous selection, not an unresolved menu of mutually exclusive alternatives. A recipient requiring a different choice SHALL use a counterproposal. Any other previously applicable binding terms SHALL remain applicable unless expressly replaced in the complete proposed set, consistent with the conditional framework. An accepted proposal SHALL NOT be modified after acceptance.

Where requestedDeliveryInfo is used in the same proposal as direct deliveryMethod or courierName, the information SHALL be consistent; implementations SHOULD avoid redundant values. A transaction-specific authorized address SHALL take precedence over a descriptive agency address as specified by the delivery provisions. An address SHALL NOT be inferred from a network symbol. A conversion requiring previously absent delivery information SHALL NOT proceed to fulfillment until that information has been established. The recipient MAY counterpropose the needed delivery arrangements. An accepted proposal SHALL NOT be treated as authority to disclose patron information unnecessarily.

An agreed dueDate SHALL be distinguishable from proposalExpiresAt, retryBefore, retryAfter and needBeforeDate. The proposed deadline in conditionInfo SHALL NOT establish that a loan has been dispatched or an electronic license issued. The supplying agency reports the effective authorized due date in statusInfo when Loaned, consistent with the accepted terms and the actual authorized lending period. Subsequent approved changes, including renewals and recalls, follow the existing loan rules.

### 3.2 Bibliographic substitution and copy scope

The offering agency SHALL identify an alternative bibliographic resource or manifestation sufficiently for the recipient to determine whether it meets the original need. Where an edition, record identifier, publication category or manifestation differs, the offered description SHALL identify the alternative and SHOULD include the relevant bibliographicItemId or bibliographicRecordId where known and appropriate. A record identifier for the original manifestation SHALL NOT be represented as identifying the alternative unless that identifier actually applies.

Where bibliographicInfo is supplied in a proposal, it describes the effective offered resource and scope; it is neither a patch to the original bibliographic record nor authorization to modify it. The offered description SHALL include the information necessary to identify the alternative and the offered component or page range. The existing availableItems structure SHALL be used for an offered subset of requested structured units, in accordance with the multi-volume requirements. The original citation SHALL remain available. An agreed Loan of the whole physical book does not retain a Copy's page-range restriction as a limitation on the loaned physical object.

For Loan to Copy conversion, the offered components or pages SHALL be stated sufficiently for the recipient to determine what will be supplied. A request for a whole publication SHALL NOT be interpreted as agreement to receive an unspecified excerpt. An offer of a copy SHALL NOT imply permission to copy the entire publication. Applicable authorization, licensing, copyright compliance and any necessary requester declarations SHALL be established independently of format or service conversion. A change in service type SHALL NOT silently convey a copyright-compliance declaration for the new use; where required it SHALL be established before fulfillment using the applicable service/request and communication provisions. The standard does not determine the legality of copying a particular resource.

### 3.3 Actual fulfillment

For converted fulfillment the supplying agency SHALL communicate the actual serviceType and, where relevant, itemFormat in deliveryInfo. The agreed publication type and alternate bibliographic description remain associated with the retained accepted set or the effective Retry Request; no duplicate publicationType in DeliveryInfo is introduced. The supplied resource SHALL conform to that effective description. A materially different resource SHALL NOT be presented as conforming merely because its format or service type matches. Existing supplier identification, authorized delivery address, physical item identifier, shipping, return and electronic access rules apply.

## 4 Conditional conversion within the original transaction

The conditional framework SHALL be used when agreement to alternative fulfillment is sought within the original transaction.

1. The agency proposing conversion SHALL communicate the complete condition set, including conditionSetId and proposalExpiresAt, and the relevant alternative terms. The initial supplier-originated proposal SHALL be communicated using RequestResponse, or StatusChange for a later proposal, with ConditionsPending as applicable.
2. The agency receiving the offer SHALL determine whether the alternative is acceptable and whether its implementation can manage the resulting service lifecycle.
3. Acceptance SHALL use the existing AcceptConditions action or ConditionsAccepted reason, as applicable, and a direct conditionSetId referencing the specific proposal. Counterproposal, rejection and withdrawal SHALL follow the existing conditional rules.
4. When the supplier recognizes the agreement and commits to fulfillment, it SHALL report WillSupply or the applicable transition under the established conditional workflow. A confirmation of receipt or acceptance for processing SHALL NOT constitute acceptance of the condition set.
5. Fulfillment SHALL follow the agreed service lifecycle using the same requesting and supplying agency request identifiers.

An agency SHALL NOT issue or accept a conversion proposal if it cannot support its resulting operational responsibilities. A recipient MAY pursue a new attempt using Retry rather than accept an incompatible conversion. A rejected or expired condition proposal SHALL NOT be accepted retroactively or automatically transformed into an agreement on a new transaction. A later retry SHALL be separately authorized and correlated; the old negotiation SHALL be conclusively resolved before fulfillment is attempted elsewhere.

A broker acting only as an intermediary MAY relay proposals and decisions and preserve their identities; it SHALL NOT independently bind another agency to a conversion, consistent with the existing conditionals and broker provisions. A broker acting as a responsible protocol party MAY make decisions in its own authorized capacity.

## 5 Automated or manual retry

### 5.1 Retry offer and replacement request

A supplying agency unable to fulfill the request under its existing terms MAY communicate RetryPossible and retryInfo under the established retry workflow. RetryPossible indicates that the preceding attempt is not eligible for fulfillment on its existing terms and an alternative attempt may be submitted. It SHALL NOT be treated as a supplier commitment to fulfill a future request, a reservation of the offered resource, or an acceptance of revised terms.

A requesting agency MAY generate a Retry Request automatically when the alternative conforms to applicable patron authorization, institutional policy, operational capability, deadlines and financial limits. Otherwise, staff or patron input MAY be necessary. The standard does not prescribe the policy used to decide whether automatic retry is appropriate. A retry SHALL NOT silently increase scope or cost, assume a copyright declaration, accept unacceptable format/edition changes or authorize disclosure of additional data.

A Retry Request SHALL contain a new requestingAgencyRequestId, requestType=Retry and requestingAgencyPreviousRequestId identifying the immediately preceding requesting agency transaction. When issued by the same requesting agency, the previous identifier SHALL be interpreted in that agency's identifier space. The new Request SHALL communicate the selected effective bibliography, publication, service, item format and applicable delivery and billing requirements in their existing Request structures. It SHALL preserve applicable constraints, including needBeforeDate, unless a permitted explicit change has been established.

Where an alternative offer contains a binding requirement not expressed by the existing Request fields (for example a specific due date), the Retry Request MAY carry a new initial conditionInfo proposing the complete binding terms to the supplier. The new proposal SHALL use a new conditionSetId associated with the replacement transaction and its own proposalExpiresAt. The supplier SHALL explicitly accept that proposal before dependent fulfillment. A prior conditionSetId SHALL NOT be reused as though it were an accepted agreement in the new transaction. In the common case, a Retry Request with no additional terms needing agreement SHALL use ordinary RequestResponse/WillSupply processing; no additional negotiation is required.

The retryBefore and retryAfter elements remain specific to the time window for submitting a Retry Request. They SHALL NOT be treated as proposalExpiresAt, a loan dueDate or a guarantee of supply. The retry SHALL satisfy applicable retry-window restrictions and the relevant needBeforeDate. A technical retransmission of an identical logical Retry Request SHALL retain its messageId and request identifier and SHALL NOT create another replacement transaction.

A retry is normally addressed to the supplier that offered the alternative. Where a broker knows the original supplier and its authorized route, it MAY reuse established locate and addressing information. A retry SHALL NOT imply an obligation to repeat locate or directory discovery unnecessarily, nor imply authority to route to an unrelated supplier. Identifiers and references across broker exchanges SHALL remain in their assigning contexts. An independently selected new supplier receives a separate authorized fulfillment attempt, not an assumed continuation of another supplier's offer.

### 5.2 RetryAccepted

| Status | Semantics |
|---|---|
| RetryPossible | The supplying agency cannot fulfill the preceding attempt under its existing terms and indicates an opportunity for submission of a distinct Retry Request. The preceding attempt is not eligible for concurrent fulfillment. |
| RetryAccepted | The supplying agency has accepted a distinct, validly correlated Retry Request as the established replacement attempt. The preceding attempt is terminal for fulfillment. This status makes no assertion about subsequent processing or successful fulfillment of the replacement. |
| Unfilled | The supplying agency cannot fulfill the transaction to which this status applies. It is not a synonym for a previously submitted replacement attempt. |

The supplying agency SHALL communicate RetryAccepted on the preceding transaction when it establishes and accepts the new Retry Request as a valid replacement for that attempt. The supplying agency SHALL report it by SupplyingAgencyMessage with reasonForMessage=StatusChange and statusInfo/status=RetryAccepted. The header SHALL retain the predecessor's requestingAgencyRequestId and supplyingAgencyRequestId. lastChange SHALL identify the transition on the predecessor. The new Retry Request's previous-request reference establishes the transaction link; inReplyTo MAY additionally correlate the event to the specific new Request message when its identity is known across that exchange. It SHALL NOT replace the previous-request identifier. The replacement's own messages SHALL use its own transaction identifiers.

Establishment and acceptance of the replacement SHALL be distinct from a transport confirmation, authentication decision, supplier commitment or successful fulfillment. The supplier SHALL preserve the identified predecessor and replacement relationship and prevent the preceding attempt from being dispatched or fulfilled. The transition to RetryAccepted SHALL NOT depend on the new attempt reaching WillSupply, Loaned or CopyCompleted.

Where the replacement cannot be established because a message is invalid, unauthorized, rejected by duplicate checking or not a recognizable retry, the preceding transaction SHALL NOT be reported as RetryAccepted merely because an HTTP submission was attempted. Where the retry is established and accepted as the replacement and later encounters an application error or becomes Unfilled, RetryAccepted on the predecessor SHALL remain unchanged. The applicable error or fulfillment outcome belongs to the replacement transaction. The preceding transaction SHALL NOT reopen automatically. No Error or RetryError lifecycle status is introduced. A rejected retry that has not established a replacement leaves the predecessor RetryPossible; the applicable error-handling provisions communicate the failure when an exchange occurs. The requester MAY surface the failure for staff intervention. If a retry fails locally before transmission, no supplier status change is implied. Duplicate checking SHALL distinguish a legitimate correlated replacement from retransmission of an already accepted retry and from an unauthorized concurrent request.

Only the supplier responsible for the preceding transaction is authoritative for that transaction's RetryAccepted status. A requester or broker SHALL NOT synthesize it simply because a new request was sent elsewhere. In a brokered arrangement the supplier or responsible network must recognize the correlation under its authorized exchange. A status reported by one network SHALL NOT be asserted as the authoritative status of an unrelated exchange. This section defines no new cross-supplier notification requirement or arbitrary network forwarding mechanism.

RetryAccepted is terminal for fulfillment, not financial reconciliation. It SHALL NOT cancel outstanding financial obligations, imply refunds or waive previously assessed charges. Any existing applicable obligations SHALL be handled under the separate financial rules. No conversion or retry SHALL be used to circumvent the established physical or electronic loan lifecycle.

### 5.3 Resolution of RetryPossible

RetryPossible indicates an unresolved opportunity to submit a replacement Request, not an error or an active fulfillment commitment. The requesting agency MAY present it in a local manual-processing queue when automatic retry is not appropriate or cannot be completed. The standard does not prescribe the queue or user interface.

| Decision or event | Protocol outcome |
|---|---|
| Staff accepts the alternative | Submit a new correlated Retry Request within applicable time constraints. Once recognized and accepted as the replacement, the supplier reports RetryAccepted on the predecessor. |
| Staff declines the alternative | The requester MAY send Cancel; an affirmative CancelResponse reports Cancelled on the predecessor. No replacement is created. |
| Staff elects to pursue another supplier | Resolve the existing attempt first (for example, by confirmed cancellation or Unfilled), then submit a separate authorized Request to the other supplier. The original supplier does not report RetryAccepted solely because of the new attempt elsewhere. |
| Retry window expires without an established replacement | Where retryBefore was specified and no timely replacement remains unresolved, the supplier SHALL communicate Unfilled by StatusChange. A late retry SHALL NOT silently reopen the predecessor. |
| Automated retry is blocked locally (for example by duplicate checking) | No new Request or protocol error is transmitted. The predecessor remains RetryPossible until resolved; staff MAY correct the local issue, submit a valid retry, decline or allow the stated window to expire. |
| Retry transmitted but rejected before establishment | The applicable error/confirmation contract governs the failed message; the predecessor remains RetryPossible until resolved. No RetryError status is introduced. |
| Established replacement later becomes Unfilled | The replacement reports Unfilled. The predecessor remains RetryAccepted. |

If no retryBefore is supplied, this section imposes no default retry deadline. The applicable needBeforeDate and the existing cancellation and fulfillment requirements remain in force. An uncertain timely retry SHALL be reconciled before expiry is treated as conclusive or a competing replacement is created.

### 5.4 Retry information parity

The following candidate changes support structured alternatives and the same selection semantics where suitable. Existing repeatability in retryInfo is preserved: alternatives MAY be offered; an actual Retry Request SHALL identify a definite selected option compatible with the requested service. Multiple values SHALL NOT be taken as permission to select contradictory terms.

| Element | conditionInfo | retryInfo |
|---|---|---|
| edition | In offered bibliographicInfo | Existing direct repeatable edition; new bibliographicInfo MAY describe the alternative edition and identifiers. |
| itemFormat | Optional | Existing repeatable itemFormat. |
| volume or structured units | availableItems | Existing repeatable volume; proposed optional availableItems for structured alternatives. |
| serviceType | Optional | Existing optional serviceType. |
| serviceLevel | Optional | Existing repeatable serviceLevel. |
| deliveryMethod | Optional | Existing repeatable deliveryMethod. |
| courierName | Optional | Existing repeatable courierName. |
| paymentMethod | Optional | Existing repeatable paymentMethod. |
| publicationType | Proposed optional | Proposed optional. |
| bibliographicInfo | Proposed optional | Proposed optional. |
| dueDate | Proposed optional binding term | Proposed optional offered deadline; explicit agreement in new conditionInfo when required. |
| requestedDeliveryInfo | Proposed optional | Proposed optional. |
| retryBefore, retryAfter | Not applicable | Existing optional. |
| proposalExpiresAt | Existing mandatory | Not applicable. |

Where both legacy edition/volume fields and structured descriptions are present, they SHALL be consistent; structured availableItems and legacy volume SHOULD NOT both be used for the same offer. The retry offer SHALL identify the offered resource/portion when the alternative differs materially. Retry timing fields SHALL NOT be mirrored into conditionInfo.

Financial and lending conditions remain governed by the conditional framework. This proposal does not restore removed offeredCosts or loanCondition fields to retryInfo. Additional binding terms that must be agreed on the replacement SHALL be established through its own conditional negotiation; ordinary maximumCosts and applicable policies retain their meanings. An automated retry SHALL NOT be taken as acceptance of an unspecified fee or restriction.

## 6 Implementation and discovery

Support for a specific in-transaction conversion SHALL be distinguishable from support for that retry path. Implementer profiles SHOULD disclose such capabilities separately for requesting and supplying roles and, where relevant, service/publication/format combinations. Automatic generation of a retry is a local capability subject to policy; the receiving party need not know whether the Retry Request was generated automatically or manually. A disclosure SHALL NOT constitute authorization or acceptance of a particular conversion.

Examples of capability pairs include Copy to Loan, Loan to Copy, print Loan to electronic Loan, electronic Loan to print Loan, and alternative edition. These are not new closed codes in this amendment. The implementer profile work SHALL establish the machine-readable structure for advertising capabilities.

Implementations SHALL NOT assume that an implementation supporting Loan and Copy separately supports conversion between them in the same transaction. Implementations MAY create a correlated local operational record for the effective service while retaining the original ISO transaction identifiers. Neither local NCIP actions nor local identifiers SHALL be required in ISO 18626 messages solely to establish such support.

## 7 Correlation, confirmation and operational failures

Each logical message SHALL use the common message identification and confirmation requirements, including messageId and applicable inReplyTo. The predecessor/replacement link SHALL NOT be substituted for a message correlation identifier or conditionSetId. Distinct exchanges SHALL retain distinct identifiers. Duplicate transmission of a Retry Request or its confirmation SHALL NOT create or close a transaction twice.

Where a response is uncertain, a requester SHALL reconcile the outcome before independently creating another attempt that could result in duplicate fulfillment. Authentication and authorization failure SHALL prevent business processing as specified by the authentication and authorization provisions. An authenticated and authorized processing failure SHALL be handled by the applicable error-handling contract. Errors do not automatically change business status. This document does not preempt the protocol-wide error handling sprint.

## 8 Candidate schema amendments and integration

The proposed amendment adds RetryAccepted to type_status and the alternative terms identified in Sections 3 and 5 to the existing conditionInfo and retryInfo structures. A candidate structural syntax retains original proposal identifier and expiry ordering, existing condition categories and the retry header/old term order. Alternative fulfillment fields are optional and the existing non-empty condition proposal requirement remains. Bibliographic and delivery structures are reused. No conversionInfo wrapper, new action, new top-level message type or new transaction identifier is proposed. The example-validation XSD is a provisional implementation of these choices, not an adopted XSD.

The following changes SHALL be incorporated into the consolidated conditional negotiation text:

> The original Request SHALL be retained as submitted. Acceptance of a condition set containing alternative service, bibliographic, format, publication or delivery terms SHALL NOT modify the original Request. The original requested terms, accepted terms and actual fulfillment SHALL remain distinguishable. The accepted condition set SHALL govern subsequent fulfillment, subject to independently applicable authorization and the existing lifecycle requirements. A retry creates a distinct correlated Request and SHALL NOT reopen the preceding negotiation.

The existing provisions on immutable accepted condition sets, availableItems, financial conditions, proposalExpiresAt and broker relay authority remain in force. Amend descriptions of RetryPossible and terminal status to include RetryAccepted. Update ebook lending, core messages/elements, broker and implementer-profile references in the consolidated review. No claim is made that XSD validity alone establishes business conformance.

## Annex A (informative) — Five conversion scenarios

The companion message chains provide both workflows from the initial Request through terminal fulfillment, including protocol confirmations. All institutions, addresses, titles, identifiers, dates and examples are illustrative. No statements about current vendor support are made.

| Scenario | Original need | Agreed or replacement fulfillment | Conditional lifecycle | Retry lifecycle |
|---|---|---|---|---|
| 1 Copy to Loan | Entire printed book, pages 1–400 requested as copy | Printed Loan, due 1 May 2027 | Same IDs; physical receipt, circulation and return | Predecessor RetryAccepted; new Loan record and IDs |
| 2 Loan to Copy | Whole printed book | PDF copy of Chapter 4, pages 85–110, expressly accepted | Same IDs; CopyCompleted | Predecessor RetryAccepted; new Copy record and IDs |
| 3 Print to Ebook | Printed Loan | EPUB electronic Loan | Same IDs; license termination or expiry | Predecessor RetryAccepted; new EBook Loan |
| 4 Ebook to Print | EPUB electronic Loan | Printed Loan and physical delivery instructions | Same IDs; physical receipt, circulation and return | Predecessor RetryAccepted; new printed Loan with delivery instructions |
| 5 Alternative edition | Third-edition printed Loan | Fourth-edition printed Loan, distinct bibliographic identifier | Same IDs; standard physical lifecycle | Predecessor RetryAccepted; new fourth-edition Loan |

Typically the first two are harder for applications with separate Loan and Copy lifecycle models. Electronic-to-physical and physical-to-electronic conversions leave the service type unchanged but may change operational fulfillment and return behavior. Alternative edition generally does not change the lifecycle. NCIP AcceptItem and local checkouts, document delivery, license activation and patron notification are implementation events; the examples identify them in narrative rather than invent ISO messages. The five pairs are independent alternative scenarios, not sequential operations on the same patron request.

## Annex B (informative) — Committee review

Jakub's concern CL-01 asks for negotiation inside the same supplier transaction, preserving identifiers and avoiding unnecessary repeated broker locate/address processing; it also requests retry field coverage in conditionInfo. The conditional and retry alternatives, term parity table and identity/correlation requirements address that concern at the design level. The committee should review:

- Whether RetryAccepted should be adopted as the terminal predecessor status and the proposed supplier recognition boundary; whether it needs an explicit successor reference beyond the Retry Request's previous ID and message correlation in distributed/brokered cases.
- Whether proposed direct fields or reusable restricted bibliographic/delivery types are preferred; the examples use the existing full structures for review.
- Whether a fixed due date in a retry offer should require an explicit initial condition proposal as illustrated, and how any additional binding financial or lending terms are carried forward without ambiguity.
- Whether any copy-specific copyright declarations beyond existing structures are necessary when conversion changes the requested use.
- Which conversion capabilities should be independently declared by requester and supplier; the profile sprint should establish the encoding.
- How deployed systems handle local NCIP/ILS receipt, checkout, due date, document delivery and returns when the originally requested service differs from the effective service. Test against actual implementations rather than assuming schema interoperability guarantees workflow interoperability.
- Confirm error and confirmation contract, including retry recognition versus later asynchronous failure, during the error-handling sprint.

The request conversion proposal remains open for a dedicated revision phase before consolidation and committee circulation. The candidate XSD and message chains are review material; no committee approval or integration testing is implied.
