# Electronic lending

**ISO 18626:2027 — Working draft v0.8, 30 December 2026**  
**Schema baseline:** `ISO-18626-2027-statusInfo.xsd`.  
**Candidate schema:** `ISO-18626-2027-ebookLending.xsd`.  
**Status:** Sections 1–7 are proposed normative text; Annexes A–C are informative. Sections 2.3–2.5 specify the accessInfo addition and usage limits; Section 2.6 proposes the EBook open code. No new service types, statuses, actions or message reasons are introduced.

## 1 Scope

A loan may be fulfilled through the temporary transfer of a physical item, the provision of a digital resource for temporary use, or the provision of temporary access to a remotely hosted resource. The mechanism of fulfillment SHALL NOT, in itself, determine the service type.

Electronic lending SHALL be represented using the existing `Loan` service type. The provision of a digital reproduction for retention SHALL be represented using the existing `Copy` service type. A request MAY use `CopyOrLoan` where either service is acceptable.

The protocol SHALL remain independent of the technologies used to deliver electronic resources, manage access rights, enforce lending periods or terminate access.

This standard specifies the communication of electronic lending transactions between requesting and supplying agencies. It does not confer rights to reproduce, distribute, lend or provide access to protected resources, determine the legality of a lending arrangement, override applicable copyright law or licence agreements, or endorse any particular electronic lending model. The use of a digital rights management mechanism does not, of itself, establish authorization to lend a resource.

## 2 Request and fulfillment

The requesting agency MAY communicate the desired resource format using `serviceInfo/itemFormat` and desired delivery method using `requestedDeliveryInfo/deliveryMethod`. If the supplier proposes a material change to the requested service or binding requirements, the applicable conditional negotiation workflow SHALL be used before fulfillment. Discovery of supplier capabilities, reading-system compatibility, licensing platforms and rota selection is outside the scope of this clause.

An electronic loan SHALL commence when the supplying agency dispatches the digital resource or the information necessary to access it to the requesting agency. The commencement of the loan SHALL NOT depend on delivery to, activation by, download by or first use by the patron.

The supplying agency SHALL report fulfillment using a Supplying Agency Message containing:

| Element | Occurrence for electronic fulfillment | Semantics |
|---|---|---|
| `messageInfo/reasonForMessage` | 1 | `RequestResponse` for an initial response fulfilling the request or `StatusChange` for a subsequent fulfillment transition. |
| `statusInfo/status` | 1 | `Loaned` for a fulfilled electronic loan. |
| `statusInfo/dueDate` | 1 | Date and time at which the electronic loan is due to end. |
| `statusInfo/lastChange` | 1 | Date and time of the fulfillment status transition. |
| `deliveryInfo/dateSent` | 1 | Date and time of dispatch of the resource or access information. |
| `deliveryInfo/URL` | 0..1 | Location from which a resource, license or hosted access may be obtained; SHALL be present when the resource is supplied by a URL communicated in this message. |
| `deliveryInfo/accessInfo` | 0..1 | Opaque patron reference, resource-specific access credential and/or notified usage limits, where applicable. |
| `deliveryInfo/deliveryMethod` | 0..1 | Actual delivery method, where communicated. |
| `deliveryInfo/itemFormat` | 0..1 | Actual format of the supplied resource, where communicated. |
| `deliveryInfo/serviceType` | 1 | `Loan` for electronic loan fulfillment. |

A physical item barcode, physical shipping information and a physical return address SHALL NOT be required solely to fulfill an electronic loan. Dispatch to the requesting agency does not imply dispatch to the patron. The ordinary protocol confirmation SHALL NOT constitute patron activation or proof of access.

The expiry of the loan SHALL be communicated to the requesting agency using `statusInfo/dueDate`. For an electronically enforced loan, the supplying agency SHALL communicate a dueDate consistent with the authorized lending period established by the electronic lending platform. No separate link-expiration date is introduced by this clause. The manner in which the lending platform communicates or enforces the authorized period to the end user is outside the scope of this standard.

### 2.1 Communication of revised due dates (physical and electronic loans)

The requirements in this subclause apply to both physical and electronic loans.

The supplying agency SHALL communicate any change to the authorized dueDate of an outstanding loan to the requesting agency, irrespective of whether the change originated with the requesting agency, the supplying agency, the patron or the electronic lending platform. Where the change does not result in a fulfillment status transition and is not a response to an existing requesting agency action, the supplying agency SHALL communicate the revised dueDate using a Supplying Agency Message with reasonForMessage set to Notification and the applicable statusInfo.

Where a revised dueDate accompanies a renewal response or a fulfillment status transition, it SHALL be communicated in the corresponding message. An additional Notification SHALL NOT be required solely to repeat that revised date. Whenever a revised dueDate is communicated, statusInfo SHALL be present, together with the applicable status and lastChange. If the status remains unchanged, lastChange SHALL retain the date and time of the existing status transition. The requesting agency SHALL update the effective dueDate from the applicable supplier message even when status and lastChange remain unchanged.

| Circumstance | reasonForMessage | statusInfo/status | statusInfo/dueDate |
|---|---|---|---|
| Initial electronic fulfillment | RequestResponse or StatusChange | Loaned | Original due date |
| Renewal requested through ISO 18626 and granted | RenewResponse | Applicable status | Revised due date |
| Renewal refused without a status or date change | RenewResponse | Unchanged; MAY be omitted with statusInfo | Unchanged |
| Renewal granted through the lending platform, or independent supplier extension or other date correction without status change | Notification | Applicable existing status | Revised due date |
| Recall resulting in a revised return deadline or electronic loan end date | StatusChange when fulfillment status changes to Recalled | Recalled | Revised due date |
| Confirmed early return, immediate termination or completion upon expiration | StatusChange | LoanCompleted | No revised due date required solely to communicate completion |

A dueDate is the authorized deadline, not the actual date and time of loan completion. Completion SHALL be communicated by the applicable fulfillment status and lastChange. An independent update to an outstanding loan's dueDate SHALL NOT be inferred from passage of time or from an unrelated message that omits statusInfo. The mechanisms by which an external platform informs the supplying agency of lending events are outside the scope of this standard.

### 2.2 File transfer and media type support

For electronic fulfillment, the supplying and requesting agencies SHALL ensure that the file transfer mechanisms used for the supported delivery workflows accommodate the media types of the electronic resources, licenses and packages being exchanged. A receiving implementation SHALL NOT presume that all electronically delivered objects are PDF documents or interpret an accepted publication format as requiring delivery of the complete publication file rather than an associated license document.

Where the delivery mechanism communicates a media type, the supplying agency SHALL identify the transferred representation accurately. Intermediaries and receiving implementations SHALL preserve the transferred representation and its media type information as applicable to the delivery mechanism. The media type SHALL NOT by itself be interpreted as asserting the presence or absence of access restrictions or the service type.

NOTE — An implementation supporting electronic lending may encounter publication formats or license-document media types that are not supported by document delivery software configured for scanned articles. File extensions and media types may be identical for protected and unprotected publications. Implementers should review supported types, file handling, transfer size limits, validation, security controls and delivery to the patron. Existing security controls remain applicable; support for additional formats does not imply that validation or malware inspection is to be bypassed.

Illustrative examples (not an exhaustive or mandatory format list):

| Delivered representation | Typical extension | Media type |
|---|---|---|
| PDF publication | .pdf | `application/pdf` |
| EPUB publication, with or without LCP protection | .epub | `application/epub+zip` |
| LCP License Document | .lcpl | `application/vnd.readium.lcp.license.v1.0+json` |
| LCP-protected PDF package | .lcpdf | `application/pdf+lcp` |

The examples are drawn from [Readium's file-format documentation](https://readium.org/swift-toolkit/3.8.0/documentation/readium/readium-lcp/) and the [LCP for PDF specification](https://readium.org/lcp-specs/notes/lcp-for-pdf.html). No DRM technology or particular transfer mechanism is required.

### 2.3 Electronic resource access information

The requesting agency MAY supply an opaque patron identifier using the existing `patronInfo/patronId`. An identifier communicated for this purpose SHOULD be transaction-scoped and SHALL NOT disclose or permit straightforward derivation of the patron's institutional identifier. The association between this identifier and the actual patron is maintained by the requesting agency. A patron name, email address or institutional login credential SHALL NOT be required solely for electronic fulfillment through this mechanism.

The supplying agency MAY include `accessInfo` within deliveryInfo in an electronic fulfillment or subsequent access-information message to support local patron notification and authorized troubleshooting, and communicate the usage restrictions of the supplied resource.

| Element | Occurrence | Semantics |
|---|---|---|
| `deliveryInfo/accessInfo` | 0..1 | Access information applicable to the delivered electronic resource in the transaction. |
| `accessInfo/patronId` | 0..1 | Echo of the requesting agency's opaque patron identifier where provided and applicable. |
| `accessInfo/accessCredential` | 0..1 | Resource- or loan-scoped passphrase, password or access code necessary to open or access the supplied electronic resource. |
| `accessInfo/printingLimit` | 0..1 | Maximum number of pages permitted to be printed over the lifetime of the supplied license or access entitlement; -1 denotes unlimited and 0 denotes prohibited. |
| `accessInfo/copyingLimit` | 0..1 | Maximum number of textual characters permitted to be copied to the clipboard over the lifetime of the supplied license or access entitlement; -1 denotes unlimited and 0 denotes prohibited. |

Where present, accessInfo SHALL contain at least one of its four components. Each component MAY occur at most once, in the order patronId, accessCredential, printingLimit, copyingLimit. PatronId and accessCredential SHALL be non-blank when present. The supplying agency SHALL NOT substitute a supplier-assigned account identifier for the requesting agency's patronId or use accessCredential to communicate institutional passwords, reusable account credentials or provider administrative secrets. The supplying agency SHALL preserve the exact patronId and credential values without modification. A requester-issued patronId or credential already known to the requesting agency need not be repeated solely for fulfillment. Passwordless electronic delivery does not require accessInfo unless a patron reference or usage limit is communicated.

The exchange of access credentials SHALL use authenticated, confidential communication. Only parties authorized to receive the credential MAY access it; where a broker is not authorized to access the credential, an agreed mechanism providing confidentiality to the intended agency or protected retrieval SHALL be used instead. These safeguards also apply to credential-bearing access URLs. Agencies SHALL protect such secrets against unauthorized access in transit and at rest, SHALL NOT reproduce them in ordinary logs, diagnostic traces, confirmations, notes or error reports, and SHOULD retain them only for as long as required for authorized fulfillment and support. Local patron notification SHALL convey access information only to the authorized recipient. The specific means of local notification is outside the scope of this standard.

The requesting agency MAY undertake authorized local checks of the received file, license or access information. Local troubleshooting SHOULD avoid consuming patron entitlements, changing license state, initiating a return or otherwise interfering with the patron's authorized access. This clause does not authorize bypassing access controls.

### 2.4 Communication of electronic usage limits

The supplying agency SHALL communicate the applicable printingLimit and copyingLimit with electronic fulfillment when those quantitative limits are known and can be expressed in the defined units. The requesting agency MAY use these values in its local fulfillment notification to the patron. The values communicate the actual supplied usage allowances; they are not a proposal, condition requiring acceptance, or criterion for supplier eligibility. Discovery of eligible suppliers, rota selection and local policy are outside the scope of this standard.

Both limits use type_usageLimit, an integer restricted to values greater than or equal to -1.

| Value | Meaning |
|---|---|
| `-1` | No quantitative limit under the supplied access rights. |
| `0` | The corresponding operation is prohibited under the supplied access rights. |
| Positive integer | Maximum number of pages printable (printingLimit) or textual characters copyable to the clipboard (copyingLimit). |
| Element omitted | No value communicated; SHALL NOT be interpreted as unlimited. |
| Integer below -1 or non-integer | Invalid. |

The values express total authorized allowances over the lifetime of the license or access entitlement, not remaining allowances or allowances per operation, session or device. The manner of counting printed pages or copied characters and enforcing these limits is determined by the lending platform. CopyingLimit concerns textual copying to the clipboard; it SHALL NOT be interpreted as a general authorization to reproduce or redistribute the resource. A value of -1 SHALL NOT imply an absence of copyright or other applicable use restrictions.

Where the supplying agency communicates a revised usage limit for an existing loan, it SHALL use the corresponding element within deliveryInfo/accessInfo. Where no fulfillment status or dueDate changes, a Notification MAY convey the revised limit without statusInfo. An omitted limit in a subsequent message SHALL NOT of itself change a previously communicated limit. A renewal or replacement access credential SHALL NOT of itself imply a new or replenished printing or copying allowance. Monitoring of remaining allowances and technical enforcement are outside the scope of this standard.

### 2.5 Schema amendment

The schema adds accessInfo as one optional element immediately after deliveryInfo/URL and before deliveryMethod, with four optional components and a nonempty group requirement. PrintingLimit and copyingLimit share the simple datatype type_usageLimit. No new request element, service type, status, action or message reason is introduced.

### 2.6 Electronic book designation

An electronic book SHALL be identified using the proposed EBook open code in the existing `publicationInfo/publicationType` element when the requesting agency specifically requests an electronic book and uses the ISO publication type vocabulary. The designation communicates the requested resource category independently of the service type, technical item format, delivery mechanism and access restrictions.

Proposed addition to the PublicationType open code list:

| Element | Value | Definition |
|---|---|---|
| PublicationType | `EBook` | Book in electronic form, including a downloadable electronic book or a remotely hosted electronic book. |

The code does not require a particular file format, access technology or lending model. The use of EBook SHALL NOT of itself establish copyright compliance, authorization to lend, a Loan service type or the existence of digital rights management. A copy derived from a printed publication SHALL NOT be identified as EBook solely because the copy is delivered electronically.

| Requested resource and service | publicationType | serviceType | itemFormat |
|---|---|---|---|
| Printed book loan | Book | Loan | Printed |
| Electronic book loan in EPUB | EBook | Loan | EPUB |
| Electronic book loan, format not specified | EBook | Loan | omitted |

The existing Book code SHALL NOT of itself be interpreted as exclusively a printed book. When a printed book is specifically requested, the requesting agency SHOULD communicate Printed in serviceInfo/itemFormat. Requests that omit itemFormat or publicationType SHALL NOT be presumed to request a physical book solely because of that omission.

The supplier SHALL report the actual item format in deliveryInfo/itemFormat when known and relevant to fulfillment. The publication type of the requested resource is established by the correlated request; no duplicate publicationType element is introduced in DeliveryInfo. Where a supplier proposes to fulfill a request for an electronic book with a printed book or vice versa, a change to a binding request requirement SHALL be negotiated under the applicable conditional workflow; a change in resource form SHALL NOT be inferred solely from the service type.

Implementers SHOULD distinguish electronic book requests from requests for printed books in practitioner-facing displays using the communicated publication type and item format. Capability advertisement for electronic lending and supported publication types is to be addressed in the implementer profile work.

The existing publicationType element remains an optional open-code element of type_schemeValuePair. No XSD amendment is required for this addition.

## 3 Renewal

A requesting agency MAY request renewal using a Requesting Agency Message with `action=Renew`, subject to applicable lending conditions. The ordinary protocol confirmation acknowledges the message; it SHALL NOT communicate the decision to renew or establish that the renewal operation has been successfully executed. Processing failures are distinguished from renewal decisions in Clause 6.2.

The supplying agency SHALL communicate the renewal decision using a Supplying Agency Message with `reasonForMessage=RenewResponse` and `answerYesNo`.

Where renewal is granted, the supplying agency SHALL communicate the revised `statusInfo/dueDate` and the applicable fulfillment status. A revised dueDate SHALL NOT be communicated as an approved renewal until the supplying agency has established that the authorized lending period has been extended. Where the fulfillment status remains Loaned, lastChange SHALL retain the value associated with the original status transition. A change of dueDate alone SHALL NOT constitute a status change.

Where renewal is refused, `answerYesNo` SHALL be `N`. A refusal SHALL NOT of itself alter the previously communicated dueDate or fulfillment status. The supplying agency MAY omit statusInfo where no status or date changes and no other applicable workflow requires it.

Where a renewal is initiated and granted directly through an electronic lending platform rather than an ISO 18626 Renew action, the supplying agency SHALL communicate the revised dueDate to the requesting agency using a Notification with statusInfo (or StatusChange if the fulfillment status also changes). An unsolicited renewal update SHALL NOT be represented as a response to an ISO 18626 action that did not occur.

The mechanism for updating a license, changing an access entitlement or distributing replacement access information is outside the scope of this standard. Where replacement access information is necessary, it MAY be supplied through deliveryInfo in the same transaction; this SHALL NOT of itself create a new loan or restart the lending period.

## 4 Recall

Where recall is permitted, the supplying agency MAY recall an electronic loan using the existing `Recalled` fulfillment status. A Supplying Agency Message communicating a recall SHALL contain `reasonForMessage=StatusChange` and `statusInfo/status=Recalled`. Where the recall changes the effective end of the loan, the supplying agency SHALL communicate the revised dueDate.

The requesting agency SHALL NOT interpret Recalled as confirmation that access has already terminated or that the loan is completed. Recall and confirmed termination are distinct events. The supplying agency SHALL communicate LoanCompleted when it has established that the recalled electronic loan has ended. When the recall and confirmed termination occur together, the supplying agency MAY communicate LoanCompleted directly with a note explaining that access was terminated by recall. An artificial intermediate state is not required.

A physical return shipment and a ShippedReturn message SHALL NOT be required solely because an electronic loan has been recalled. Communications between the lending platform and an electronic reader or other access mechanism are outside the scope of this standard.

## 5 Early return and expiration

An electronic loan MAY end before its dueDate through early return or other authorized termination. The mechanism through which an end user relinquishes access is outside the scope of this standard.

The supplying agency is authoritative for completion of the electronic loan. Upon establishing that the loan has ended through early return, expiration or confirmed termination after recall, the supplying agency SHALL send a Supplying Agency Message with `reasonForMessage=StatusChange`, `statusInfo/status=LoanCompleted` and the applicable lastChange.

A requesting agency SHALL NOT be required to send a ShippedReturn message to represent the return of an electronic resource. The passage of the dueDate alone SHALL NOT be interpreted by the requesting agency as a supplier-issued completion notification. An electronic loan for which termination has been established SHALL NOT be reported as Overdue solely because its dueDate has passed.

Completion of an electronic loan SHALL NOT of itself establish financial settlement. Applicable outstanding financial obligations MAY continue to be communicated independently.

## 6 Access problems

A requesting agency MAY report an inaccessible, invalid or otherwise unusable resource or access link using a Requesting Agency Message with `action=Notification` and a note describing the problem.

Reporting an access problem SHALL NOT in itself constitute cancellation, return, a renewal request or a fulfillment status transition. The supplying agency MAY communicate corrected access information in a Notification with deliveryInfo. StatusInfo MAY be omitted when there is no status or dueDate change and no applicable workflow requires it. Replacement access information alone SHALL NOT reset the agreed lending period. If remediation changes the authorized dueDate, the supplying agency SHALL communicate that date with statusInfo.

### 6.1 Compromised access credentials

Where an agency becomes aware of actual or suspected unauthorized disclosure or use of electronic resource access credentials, it SHOULD notify the other agency. The supplying agency MAY issue replacement access credentials within the existing transaction. Replacement of access credentials SHALL NOT, in itself, change the fulfillment status or dueDate of the loan. Detection, investigation and remediation of credential compromise are outside the scope of this standard.

A replacement credential SHALL supersede the previously communicated credential for the affected access entitlement. Omission of accessInfo or accessCredential from a message SHALL NOT by itself invalidate a previously communicated credential; explicit notification of invalidation or replacement MAY be communicated using the existing Notification mechanism. An agency SHALL NOT include the compromised secret in the incident report. Where the loan itself ends, the supplying agency SHALL communicate the applicable completion status under Clause 5.

A structured reason for access failure or credential compromise may be considered in the separate error and notification review; this clause introduces no new action or error code.

### 6.2 Processing errors and fulfillment status

Fulfillment status describes the state of the interagency resource-sharing transaction; an error describes a failure to process a message or perform an operation. A processing error SHALL NOT, in itself, constitute a fulfillment status or fulfillment status transition. Errors SHALL NOT replace an otherwise applicable fulfillment status. A generic `Error` fulfillment status is not introduced.

A successful confirmation SHALL NOT, in itself, establish that the requested operation was executed successfully or that a downstream agency has received or processed the message. This distinction applies to communications between agencies directly and through a broker.

Where processing of a renewal, recall, access credential replacement or another operation fails, the supplying agency SHALL retain the applicable fulfillment status and previously established dueDate and lastChange unless the circumstances of the loan independently require a change. A processing error SHALL NOT be represented as a successful renewal, recall, return or completion. An unsuccessful attempt to extend a license SHALL NOT of itself constitute a refusal to renew. Where the supplying agency determines that renewal will not be granted, it SHALL communicate that decision in accordance with Clause 3.

Where a failure results in an actual change in the fulfillment of the loan, the supplying agency SHALL communicate the applicable fulfillment status and associated dates. Reporting the processing error and reporting the fulfillment state are distinct matters.

## 7 Lending conditions

Restrictions applicable to electronic loans, including restrictions on renewal and recall, SHALL be represented using the established `conditionInfo/lendingConditions/loanCondition` mechanism where the applicable workflow calls for communication and agreement of such terms. No new conditional workflow is introduced for electronic loans. A condition SHALL NOT be inferred solely from the format, delivery method or use of a particular lending platform.

A recognized condition prohibiting renewal or recall SHALL be honored. A request for renewal that cannot be granted SHALL receive an explicit renewal response. The absence of an agreed restriction SHALL NOT be interpreted as a guarantee of renewal.

---

## Annex A (informative) — Message examples

The examples use a fictional title and illustrative agency transaction identifiers. All messages require the ordinary corresponding ISO 18626 confirmation; confirmations are omitted for brevity. The examples use a single electronic loan per transaction; alternative renewal, recall, credential and return branches are identified below and are not successive events in one loan. A.15–A.16 form a separate hosted-access transaction. A.18 illustrates a separate physical book request for comparison. All credential values and URLs are fictitious.

The resource may be provided through a downloadable license file (for example, an LCP license) or a hosted reading link. These examples do not prescribe a DRM technology. Delivery codes with an explicit example.org scheme are illustrative local values, not proposed or asserted ISO open-code registry entries. EBook is the proposed ISO PublicationType open-code addition; EPUB, PDF, Printed and Book are existing ISO open codes. The link identifies an illustrative endpoint and contains no real credentials.

### A.1 Request for an electronic loan

The requesting agency requests an EPUB loan, supplied through a link. The request includes a fictional opaque patron reference without a patron name, email address or institutional login information.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-04T14:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in Urban Design</title>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>EBook</publicationType>
    </publicationInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
      <itemFormat>EPUB</itemFormat>
    </serviceInfo>
    <requestedDeliveryInfo>
      <deliveryMethod ill:scheme="https://example.org/ill/delivery-methods">Link</deliveryMethod>
    </requestedDeliveryInfo>
    <patronInfo>
      <patronId>opaque-patron-4837</patronId>
    </patronInfo>
  </request>
</ISO18626Message>
```

### A.2 Electronic loan made available

The supplier directly fulfills the request with an illustrative link for obtaining a license file. The loan commences on dispatch to the requesting agency, not on the patron’s first use. The supplier echoes the opaque patron reference and communicates an illustrative loan-specific passphrase for local delivery to the patron. The license permits printing 20 pages and copying 1,000 textual characters to the clipboard over its lifetime. A hosted-access implementation could instead communicate a reading URL.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-04T15:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-01-25T15:00:00Z</dueDate>
      <lastChange>2027-01-04T15:00:00Z</lastChange>
    </statusInfo>
    <deliveryInfo>
      <dateSent>2027-01-04T15:00:00Z</dateSent>
      <URL>https://lending.example.org/loans/E20001/license.lcpl</URL>
      <accessInfo>
        <patronId>opaque-patron-4837</patronId>
        <accessCredential>EXAMPLE-LOAN-PASSPHRASE</accessCredential>
        <printingLimit>20</printingLimit>
        <copyingLimit>1000</copyingLimit>
      </accessInfo>
      <deliveryMethod ill:scheme="https://example.org/ill/delivery-methods">Link</deliveryMethod>
      <sentToPatron>N</sentToPatron>
      <itemFormat>EPUB</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.3 Renewal request

The requesting agency asks to extend the electronic loan.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-20T13:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <action>Renew</action>
  </requestingAgencyMessage>
</ISO18626Message>
```

### A.4 Renewal approved

The platform has extended the lending period. The supplier reports the new dueDate while preserving lastChange because the loan remains Loaned.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-20T13:30:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RenewResponse</reasonForMessage>
      <answerYesNo>Y</answerYesNo>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-02-08T15:00:00Z</dueDate>
      <lastChange>2027-01-04T15:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.5 Alternative: renewal refused

This is an alternative response to A.3, not a subsequent event after A.4. No status or dueDate changes.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-20T13:30:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RenewResponse</reasonForMessage>
      <answerYesNo>N</answerYesNo>
      <note>Renewal is not permitted.</note>
    </messageInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.6 Alternative: supplier recall

In this branch the supplying agency recalls the loan, establishing an earlier end date. Access has not yet been confirmed terminated.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-21T14:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <note>Access is to end at the revised due date.</note>
    </messageInfo>
    <statusInfo>
      <status>Recalled</status>
      <dueDate>2027-01-22T14:00:00Z</dueDate>
      <lastChange>2027-01-21T14:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.7 Completion after recall

The supplying agency has established that access under the loan has ended. No physical return message is required.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-22T14:01:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <note>The recalled electronic loan has ended.</note>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-01-22T14:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.8 Alternative: patron returns early

The action in the reader or platform is outside ISO 18626. The supplier communicates completion directly to the requester. This branch is independent of A.3–A.7.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-18T11:01:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <note>Early return confirmed by the lending platform.</note>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-01-18T11:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.9 Alternative: normal expiration

In the original unrenewed loan, the dueDate is reached and the supplier establishes that the loan has ended. The supplier sends completion; no return shipment is simulated.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-25T15:01:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-01-25T15:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.10 Access failure report

Alternative initial-fulfillment branch: the requester reports an unusable link. The loan is not automatically cancelled or completed.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-04T16:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <action>Notification</action>
    <note>The access link supplied with this loan does not resolve.</note>
  </requestingAgencyMessage>
</ISO18626Message>
```

### A.11 Corrected access information

The supplier remedies the access failure under the existing transaction. The original credential remains applicable. No fulfillment transition has occurred, and the previously communicated dueDate and lastChange remain in effect.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-04T16:30:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Corrected access link; the previously communicated due date is unchanged.</note>
    </messageInfo>
    <deliveryInfo>
      <dateSent>2027-01-04T16:30:00Z</dateSent>
      <URL>https://lending.example.org/loans/E20001/reissued-license.lcpl</URL>
      <deliveryMethod ill:scheme="https://example.org/ill/delivery-methods">Link</deliveryMethod>
      <sentToPatron>N</sentToPatron>
      <itemFormat>EPUB</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.12 Alternative: renewal initiated in the lending platform

No ISO Renew request was sent in this branch. The supplier communicates an unsolicited date update rather than RenewResponse.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-20T13:30:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Renewal completed directly through the electronic lending platform.</note>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-02-08T15:00:00Z</dueDate>
      <lastChange>2027-01-04T15:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.13 Alternative: suspected credential compromise

In a separate branch after A.2, the requesting agency reports suspected disclosure without including the credential itself. The loan is not thereby cancelled or recalled.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-05T13:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <action>Notification</action>
    <note>Suspected unauthorized disclosure of the electronic loan access credential. Please replace the credential if appropriate.</note>
  </requestingAgencyMessage>
</ISO18626Message>
```

### A.14 Replacement access credential

The supplying agency reissues access information after A.13. The new passphrase supersedes the old one; the previously communicated Loaned status, dueDate, lastChange and usage limits remain in effect. The omitted limits do not replenish or change the existing allowances. No statusInfo is required.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-05T13:30:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>The prior access credential has been invalidated and replaced. The authorized loan period is unchanged.</note>
    </messageInfo>
    <deliveryInfo>
      <dateSent>2027-01-05T13:30:00Z</dateSent>
      <URL>https://lending.example.org/loans/E20001/reissued-license.lcpl</URL>
      <accessInfo>
        <patronId>opaque-patron-4837</patronId>
        <accessCredential>EXAMPLE-REPLACEMENT-PASSPHRASE</accessCredential>
      </accessInfo>
      <deliveryMethod ill:scheme="https://example.org/ill/delivery-methods">Link</deliveryMethod>
      <sentToPatron>N</sentToPatron>
      <itemFormat>EPUB</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.15 Separate loan: hosted access request

A different request for a temporary hosted reading service. The EBook designation identifies the requested resource even though the requesting agency does not specify an eventual item format. The requesting agency does not need to transmit a patron identifier or separate access credential for this workflow.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-06T10:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10002</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Introduction to Textile History</title>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>EBook</publicationType>
    </publicationInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
    </serviceInfo>
    <requestedDeliveryInfo>
      <deliveryMethod ill:scheme="https://example.org/ill/delivery-methods">Link</deliveryMethod>
    </requestedDeliveryInfo>
  </request>
</ISO18626Message>
```

### A.16 Separate loan: hosted access fulfillment

The supplier provides a reading link for temporary access under an existing authorized access arrangement. No separately communicated credential or patron reference is needed. The supplier communicates unlimited printing and prohibited clipboard copying through a rights-only accessInfo. This is still a Loan.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-06T11:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10002</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20002</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-01-27T11:00:00Z</dueDate>
      <lastChange>2027-01-06T11:00:00Z</lastChange>
    </statusInfo>
    <deliveryInfo>
      <dateSent>2027-01-06T11:00:00Z</dateSent>
      <URL>https://lending.example.org/loans/E20002/read</URL>
      <accessInfo>
        <printingLimit>-1</printingLimit>
        <copyingLimit>0</copyingLimit>
      </accessInfo>
      <deliveryMethod ill:scheme="https://example.org/ill/delivery-methods">Link</deliveryMethod>
      <sentToPatron>N</sentToPatron>
      <itemFormat>PDF</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.17 Alternative: immediate recall and confirmed termination

In an alternative branch after A.2, recall and termination occur together. The supplier reports LoanCompleted directly; it need not insert a fictitious intermediate Recalled state or communicate a revised dueDate merely to describe the completion time.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-15T14:01:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-E10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-E20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <note>The supplier recalled the electronic loan and confirmed immediate termination of access.</note>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-01-15T14:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.18 Comparison: request for a printed book

A separate transaction requests the printed form of the title used in A.1. The service remains Loan, while the publication type and item format distinguish the requested resource. No electronic access information is needed.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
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
      <timestamp>2027-01-06T12:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-P10003</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in Urban Design</title>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
    </serviceInfo>
  </request>
</ISO18626Message>
```

## Annex B (informative) — Implementation notes

The candidate XSD adds only the optional accessInfo structure, its four components and shared usage-limit datatype to deliveryInfo. Existing closed service, action, reason and status codes are unchanged. NoRenewal and whether a NoRecall code is needed remain subject to the open-code vocabulary review; structured reasons for access failure or credential compromise are deferred to the broader notification/error review.

### B.1 Example — accepted renewal request followed by a processing error

This example is an alternative continuation of A.3, rather than a further event following A.4 or A.5. The existing loan remains available and its license is unchanged.

| Event | Fulfillment status | Due date | Interpretation |
|---|---|---|---|
| A.2: electronic loan fulfilled | Loaned | 2027-01-25T15:00:00Z | The resource has been supplied. |
| A.3: renewal request acknowledged | Loaned | 2027-01-25T15:00:00Z | The request has been accepted for processing; renewal has not been granted. |
| License platform fails to process renewal | Loaned | 2027-01-25T15:00:00Z | The operation failed; the loan and its authorized lending period are unchanged. |
| Retry succeeds (alternative) | Loaned | 2027-02-08T15:00:00Z | A.4 represents the confirmed extension. |
| Supplier decides renewal cannot be granted (alternative) | Loaned | 2027-01-25T15:00:00Z | A.5 represents a refusal, not merely a processing failure. |

In this example, lastChange remains 2027-01-04T15:00:00Z throughout. An asynchronous error concerning the renewal operation should be capable of being reported and correlated independently of fulfillment status. This illustrates the distinction raised by CrossLink committee feedback items 5 and 6. The general confirmation contract, asynchronous error message structure, correlation and error vocabulary remain for the separate error-handling work package. No proposed error message or additional schema element is specified here.

### B.2 Proposed publication type addition

EBook is a proposed addition to the existing PublicationType open-code vocabulary; see Section 2.6. The request examples distinguish an EPUB loan (A.1), a hosted ebook loan without a specified item format (A.15) and a printed book loan (A.18). Both forms use the existing Loan service type. The schema remains unchanged; registry acceptance and capability support are implementation and governance matters.

Supporting references: [Readium LCP 1.0](https://readium.org/lcp-specs/releases/lcp/latest.html) (passphrase-based access); [Readium License Status Document 1.0](https://readium.org/lcp-specs/releases/lsd/latest.html) (registration and lifecycle); [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) (credential-sensitive logging).

Validation: all 18 complete XML examples validated against the unchanged candidate ebookLending working XSD (SHA-256 fb129f02bdb925581ffbbb3615b12b4c44fa1abb33400b28cd3512dc130207ea) and the subsequent shippingTracking working XSD. Schema validation does not establish open-code registry membership, enforce lending-platform behavior, guarantee credential security, or verify all cross-message state semantics.

## Annex C (informative) — Example crosswalk between LCP and ISO 18626

The following example adapts slide 10 of *Whole-Ebook Lending Initiative*, presented by Allen Jones and Jill Morris at the MIT Press Library Advisory Group meeting, 29 July 2026. The LCP License Status Document (LSD) describes the state of a digital license; ISO 18626 describes the fulfillment of an interagency resource-sharing transaction.

| ISO 18626 status, action or message | LCP/LSD status or event | Implementation interpretation |
|---|---|---|
| `RequestReceived` | No license required | Supplier receives the request. |
| `ExpectToSupply` | No license required | Supplier anticipates fulfillment. |
| `WillSupply` | No license required | Supplier commits to supply. |
| `Loaned` | `ready` or `active` | The license or access link has been dispatched to the requesting agency. License issuance alone, before dispatch, does not establish fulfillment. |
| No ISO status change | `ready` → `active`; `register` interaction, where applicable | Device registration or activation does not commence a new ISO loan or reset its due date. |
| `Renew` (requesting agency action) | Renewal interaction | Request for an extension of the lending period. Renewal is not a distinct LSD status. |
| `RenewResponse` (supplying agency message, `answerYesNo=Y`) | Successful renewal | Supplier reports the revised dueDate after the license end date has been extended. |
| `RenewResponse` (supplying agency message, `answerYesNo=N`) | Renewal refused or not permitted | The existing dueDate remains in effect unless separately revised for another reason. |
| `Notification` (supplying agency message with statusInfo) | Successful renewal initiated outside ISO 18626 | Supplier reports a revised dueDate without implying that a requesting agency Renew action occurred. |
| `Recalled` | Termination initiated or scheduled; license may remain `ready` or `active` | Supplier communicates recall and, where changed, the revised dueDate. Recall alone does not establish completion. |
| `LoanCompleted` | `revoked` following recall or other confirmed termination | Supplier establishes that the loan has ended. Revocation of a replaced license alone need not end the interagency loan. |
| `LoanCompleted` | `returned` | Patron has successfully relinquished the license and the supplier confirms completion. No ShippedReturn message is required. |
| `LoanCompleted` | `expired` | The supplier establishes that the authorized loan period has ended. |
| Context-dependent | `cancelled` | Cancellation of an unactivated license may occur either before or after dispatch. Before dispatch, report the applicable transaction outcome; after dispatch, report LoanCompleted if the loan has ended, or retain Loaned if a replacement license continues the same loan. |

This crosswalk is deliberately not a one-to-one mapping. ISO 18626 describes the interagency transaction; LCP describes the digital license. The supplier determines the applicable ISO 18626 status using the circumstances of the transaction, not the license status alone. Some license events require no ISO message; several license states may correspond to the same ISO status. For example, both ready and active can correspond to Loaned once the license or access link has been dispatched to the requesting agency. The example does not establish normative state equivalence or require the use of LCP, a particular reading application or a particular integration mechanism.

In this example, the ISO dueDate corresponds to the LCP License Document's `rights.end` when an electronic loan is fulfilled or its authorized period is revised. The LSD's optional `potential_rights.end` describes a possible change, not necessarily the currently authorized expiration. The supplier communicates an approved revised dueDate only after the new lending period is established. Detection and correlation of platform events, including how the platform informs the supplying agency of early return, remain implementation matters. In an LCP implementation, printingLimit and copyingLimit may correspond to the License Document rights.print and rights.copy values (respectively pages and clipboard characters). Negative unconstrained LCP values are normalized to the ISO 18626 value -1; zero and positive integer limits retain their meanings. A missing source value may be represented as -1 only if the platform establishes that the applicable quantitative right is unlimited; mere ISO field omission does not establish that fact.

### References for the example

- Jones, Allen and Jill Morris. *Whole-Ebook Lending Initiative*. MIT Press Library Advisory Group Meeting, 29 July 2026, slide 10 (supplied presentation).
- Readium, [License Status Document 1.0](https://readium.org/lcp-specs/releases/lsd/latest.html), §§2.3, 2.6–2.7, 3.3–3.5.
- Readium, [Licensed Content Protection 1.0](https://readium.org/lcp-specs/releases/lcp/latest.html), §3.6.
