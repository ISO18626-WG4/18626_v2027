# Open codes and vocabulary governance

**ISO 18626:2027 — Working draft v0.1, 30 December 2026**  
**Status:** Sections 1–6 are proposed normative text. Sections 7–8 and Annexes A–C are informative proposals for registry governance, migration and committee review. The proposed governance role for CILLT, registry format, scheme URIs and individual values require approval. This document does not amend the core message XSD.

## 1 Scope

ISO 18626 distinguishes between closed code lists, which define protocol-defined values, and open code lists, which permit values from standardized or independently governed schemes. Open code lists provide a means of communicating additional information without requiring a revision of the core protocol.

This section specifies the identification, interpretation and use of open codes, including the publication of machine-readable vocabularies and their relationship to implementer profiles.

Open codes SHALL NOT be used to introduce new core message types, fulfillment statuses, actions, mandatory processing sequences or transaction state transitions. An open code MAY qualify an existing protocol operation or communicate an applicable restriction within the semantics of an existing element. Additional structured content MAY be communicated using the extension framework where the core schema permits extensions.

## 2 Identification and interpretation

### 2.1 Scheme and value

An open code consists of a value and its applicable scheme. The scheme identifies the vocabulary authority and version; the value identifies a member of that vocabulary. The same literal value MAY occur in different schemes or in different code lists without establishing semantic equivalence.

The existing scheme/value mechanism SHALL be used. Where the scheme attribute is omitted, the value SHALL be interpreted using the applicable default vocabulary for the element and protocol edition, as established by the standard. An explicitly agreed compatible vocabulary version MAY be used within the applicable exchange context. An implementation SHALL NOT infer a private scheme solely from an unfamiliar unqualified value.

A value drawn from an independently governed scheme SHALL carry the applicable scheme identifier. A scheme identifier SHALL be a URI. It SHALL NOT be treated as evidence of authentication, authorization or endorsement of the issuing authority. A receiving application SHALL NOT be required to dereference a scheme URI during message processing.

Code values are case-sensitive. Applications SHALL NOT assume that different spellings, capitalization or scheme identifiers represent equivalent values. Explicitly documented mappings MAY be applied without changing the original communicated scheme and value.

### 2.2 Version identity

A standardized scheme version SHALL identify a stable set of published values and their meanings. A change to the supported value set, datatype or semantic definition SHALL be published as a new scheme version. Administrative metadata or editorial clarifications that do not change permitted values or their meaning MAY be corrected without assigning a new scheme version.

A previously published value SHALL NOT be assigned a different meaning under the same scheme identifier. A versioned vocabulary used in an existing transaction SHALL NOT be silently reinterpreted because a newer vocabulary has become available.

The version of a vocabulary is independent of the edition of ISO 18626. Publication of a new open-code vocabulary SHALL NOT of itself require a new protocol namespace or revision of the core message XSD.

### 2.3 Unknown codes and application behavior

An unfamiliar scheme or value SHALL NOT, solely by being unfamiliar, constitute a structural XML validation failure when its representation conforms to the core message XSD.

Receiving applications SHALL distinguish between structural validity, recognition of a vocabulary, support for a value and the ability to carry out the associated operation. The applicable semantics of the containing element determine the required response.

Where a value is informational, an application MAY retain, display or forward the original scheme and value without interpreting it, subject to applicable disclosure requirements.

Where a value expresses a binding condition, financial obligation or other requirement that must be understood to execute an operation, an application SHALL NOT accept or execute that obligation by silently ignoring the unrecognized value. It SHALL use an applicable protocol response to indicate that it cannot proceed, seek clarification or negotiate alternative terms.

An unrecognized value SHALL NOT by itself change the fulfillment status of a transaction. The confirmation and error-handling requirements govern reporting of message processing failures. The open-code mechanism does not define a generic Error fulfillment status.

A broker forwarding an open code SHALL preserve the original scheme and value. A broker MAY apply an explicitly established equivalence for its own processing or a negotiated mapping at a network boundary, but SHALL NOT represent a materially different term as equivalent. A broker SHALL NOT accept a binding term on behalf of an agency solely because the broker recognizes the term.

## 3 Machine-readable registry

### 3.1 Publication

The designated registry authority SHALL make the standardized open-code vocabulary available in both human-readable and machine-readable forms. The two forms SHALL represent the same published values, scheme identities and definitions.

The machine-readable form SHALL be an XML registry validated against a registry XSD. The authority MAY additionally publish an XSD containing datatype definitions and enumerations derived from the registry.

The XML registry SHALL be the authoritative machine-readable source. A derived enumeration XSD SHALL identify the registry version from which it was generated. A derived artifact SHALL NOT introduce independent vocabulary definitions.

Previously published versions SHALL remain identifiable and available for interpretation of historical exchanges. The current publication SHALL distinguish active, deprecated and proposed values. Proposed values SHALL NOT be represented as approved values.

### 3.2 Registry structure

The proposed registry includes the following information. Occurrence describes the sample registry model, not the occurrence of the corresponding element in a transaction message.

| Element | Occurrence | Purpose |
|---|---|---|
| protocolVersion | Mandatory | Protocol edition associated with the registry snapshot. |
| sourceURI | Mandatory | Source of the baseline vocabulary. |
| sourceLastUpdated | Mandatory | Recorded update date of the baseline source. |
| registryVersion | Mandatory | Identifier of the particular registry release or draft. |
| lastUpdated | Mandatory | Date of the latest change to the registry. |
| lastReviewed | Optional | Date of the last completed review; omitted if not established. |
| note | Optional, repeatable | Registry-wide explanatory information. |
| defaultCodeLists | Mandatory | Container for the default vocabulary lists. |
| registeredAdditions | Optional | Separately registered values, not necessarily part of a default list. |

Each vocabulary comprises:

| Element or attribute | Occurrence | Purpose |
|---|---|---|
| name (attribute) | Mandatory | Unique code-list name. |
| scheme | Mandatory for a published baseline list | Published scheme URI; absent for a wholly new, unpublished candidate list. |
| candidateScheme | Optional for an existing list; mandatory for a new candidate list | Proposed scheme URI, not yet assigned by the authority. |
| dataType | Mandatory | Datatype of the vocabulary values. |
| code | Mandatory, repeatable | Code entries and definitions. |
| alternative | Optional, repeatable | Mutually exclusive or competing committee proposals, not part of the default candidate release. |

Each code entry comprises:

| Element | Occurrence | Purpose |
|---|---|---|
| value | Mandatory | Literal code value, unique within the list. |
| description | Optional in the sample XSD | Definition or description; the authority SHALL provide a definition for every newly published value. |
| dateAdded | Optional | Date of addition, when established by the source. |
| status | Optional in the sample XSD | Active, Deprecated or Proposed. Legacy records without a recorded status retain their published provenance; absence SHALL NOT imply that a new proposal has been approved. |
| dateDeprecated | Optional | Effective deprecation date, when established. |
| replacementValue | Optional | Recommended replacement value in the same list, where applicable. |

The sample XSD validates structure, datatype declarations and selected uniqueness constraints. The registry authority SHALL additionally verify meanings, publication provenance, release status, scheme version identity and any relationship between replacement values and existing values.

### 3.3 Relationship to the core protocol XSD

The registry XSD validates the vocabulary document. The generated values XSD validates a value against a specified enumerated vocabulary snapshot. The core protocol XSD validates the structure of ISO 18626 messages.

The core message XSD SHALL NOT restrict an open-code element to the values in a particular registry snapshot by importing the generated enumeration XSD as a mandatory restriction. Validation against a registry snapshot MAY be performed independently where appropriate. Failure to validate against one vocabulary snapshot SHALL NOT by itself establish nonconformance to the open-code mechanism.

## 4 Independently governed schemes

Vendors, consortia, national libraries and other authorities MAY maintain schemes for open-code elements. Each scheme authority SHOULD provide a stable URI, a description of the applicable element, documented definitions, datatypes and version information.

An independently governed scheme SHALL NOT redefine the core semantics of the element in which its values occur. Schemes supporting incompatible interpretations SHALL use distinct identifiers.

If additional parameters are necessary to interpret a code, the applicable core fields or extension framework MAY be used. Structured information such as an amount, duration, URL or multiple independent obligations SHALL NOT be encoded into a code string in place of available structured fields.

For example, a required insurance coverage amount belongs in the applicable financial condition, rather than in the spelling of an insured-return code.

## 5 Implementer profiles

Where implementer profiles are supported, an implementation SHOULD identify the open-code schemes and versions it supports. Capability declarations MAY be scoped to its requesting and supplying roles, and to the applicable agency, network or implementation community.

A profile declaration SHOULD distinguish support for a scheme from support for a subset of the values within that scheme where the distinction affects interoperability. The absence of a declaration SHALL NOT be interpreted as evidence that a scheme or all its values are supported.

A profile describes application capability. It SHALL NOT be interpreted as authorization for a transaction, an undertaking to supply material, an acceptance of terms or a representation of a library's circulation policy. Support for a copyright-compliance vocabulary SHALL NOT establish copyright compliance.

A shared endpoint SHALL NOT be assumed to provide identical vocabulary capabilities for all represented agencies or all networks. The applicable profile scope determines the advertised capability. The implementer profile proposal governs discovery and the representation of these declarations; this document does not introduce new message fields or endpoints.

## 6 Compatibility and deprecation

An implementation MAY support more than one version of a standardized or independently governed vocabulary. The choice of the applicable vocabulary for an exchange SHALL preserve the meaning of the communicated data.

Deprecation SHALL identify a superseded value without erasing its historical meaning. Where a replacement exists, the registry SHOULD identify it. Replacement values SHALL NOT be applied retrospectively to historical records in a manner that changes their meaning.

A recipient MAY support a deprecated value for compatibility with an earlier implementation. A sender SHALL NOT assume that a newly published value is understood by an earlier implementation. Where incompatible vocabulary support affects the ability to fulfill a request, the applications SHALL use the appropriate existing negotiation, reporting or failure-handling mechanism.

## 7 Proposed registry governance (informative)

The working group proposes that CILLT assume responsibility for the ongoing maintenance and publication of the ISO 18626 default open-code vocabularies, subject to agreement on its mandate and resources. The registry should be maintained independently of the five-year standard revision cycle.

A suggested review process is:

1. A community member, vendor, consortium or other interested party submits a proposed value, affected element, definition, rationale and interoperability use case.
2. The registry authority determines whether the proposal belongs in an existing open-code list, requires an independently governed scheme or requires a change to the standard itself.
3. Proposed values are subject to review of semantic clarity, duplication, datatype compatibility, existing implementations and any migration implications.
4. The authority publishes an approved release with the human-readable list, XML registry and any generated enumeration XSD, together with a versioned change history.
5. The authority updates the review date even when review concludes that no vocabulary changes are necessary.

A submitted or experimental value is not a published ISO code merely because it appears in a draft. The sample package intentionally includes candidate values to permit testing before approval.

The registry should preserve prior releases, provide a documented location for current and historical artifacts, and publish a means of submitting corrections and requests. Publishers may use a stable discovery URL that identifies the latest release in addition to immutable version-specific artifacts.

The registry publication process should not require implementations to fetch mutable remote content during transaction processing. Vendors may import or cache a release, validate it independently and update support according to their deployment processes.

## 8 Sample publication package (informative)

| File | Purpose |
|---|---|
| openCodes-2027.xml | Consolidated machine-readable candidate registry. |
| openCodes-2027-registry.xsd | Validates the registry document and its structure. |
| openCodes-2027-values.xsd | Generated reference XSD for the candidate default value sets, historical values, alternative proposals and separately registered additions. |
| generate-open-codes-2027-xsd.py | Generates and tests the reference XSD from the registry; the script is an example implementation, not a normative requirement. |

The proof of concept keeps the 2021 source snapshot separate from the 2027 candidate. The snapshot records a source update date of 1 August 2022. The candidate was updated on 30 December 2026. No completed CILLT review or adoption date has been asserted.

The sample namespace URIs and proposed scheme URIs are illustrative, not assigned by CILLT. A publication mechanism, stable namespace and official scheme versioning convention remain to be approved.

To generate and validate the reference XSD from the sample package, keep the four files together and run the example generator in a Python environment with lxml installed:

~~~sh
python generate-open-codes-2027-xsd.py
~~~

The generated default types include Proposed entries for committee evaluation and exclude entries marked Deprecated in the candidate. Historical and alternative types are distinct from the candidate default types. This is not a validator for the published 2021 vocabulary or a declaration that any proposed value has been adopted.

The proof of concept does not require the schema or XML registry to be retrieved by the core protocol during an exchange.

---

## Annex A (informative) — Consolidated 2027 vocabulary proposals

The following entries are derived from the candidate XML registry. They are proposed for review, not approved additions. Existing published values remain in the registry; only new values and proposed dispositions are listed here.

### BillingMethod

Source: financials.md.

| Value | Proposed definition |
|---|---|
| `Direct` | Charges are settled directly without an invoice or established billing account. |

### CopyrightCompliance

Source: National Library of New Zealand submission.

| Value | Proposed definition |
|---|---|
| `NZ-CopyrightAct1994` | Copyright Act 1994 (New Zealand) |

The preferred New Zealand proposal is general compliance. The existing `NZ-CopyrightActS54` and `NZ-CopyrightActS55` values are proposed for deprecation and retained as historical values in this candidate. If the committee instead chooses section-specific compliance, retain both existing values, add `NZ-CopyrightActS53` and `NZ-CopyrightActS56`, and do not add `NZ-CopyrightAct1994` under that alternative. The two proposals are mutually exclusive. No interpretation of the legislation or assertion of future legislative changes is made here.

### CostType

Source: financials.md.

| Value | Proposed definition |
|---|---|
| `BaseFee` | Fixed or minimum assessment for the resource-sharing service. |
| `CopyrightFee` | Copyright-related charge associated with supply. |
| `PageOverageFee` | Assessment for pages exceeding an included allowance. |
| `VAT` | Value-added tax, if separately identified. |

Retain the existing `Service`, `Shipping`, `Packaging`, `Insurance`, `Tax` and `InsuranceCoverage` values. InsuranceCoverage is a coverage amount, not a charge. Earlier lowercase examples should be reconciled to canonical spellings, including `serviceFee` to `Service`. No separate priority fee is proposed.

### LoanCondition

Source: conditionals.md and shippingTracking.md.

| Value | Proposed definition |
|---|---|
| `CulturalProtocolsRequired` | Access, use, handling or reproduction is subject to applicable cultural protocols established by the relevant cultural authority. |
| `DeleteAfterUse` | Supplied digital material must be deleted after the authorized use period where a legitimate obligation exists; applicability and exceptions require committee definition. |
| `InsuredReturnRequired` | The return shipment must be insured; required coverage amount belongs in a financial condition. |
| `NoGenerativeAIUse` | Use of supplied content with generative AI systems is prohibited under legitimately applicable terms; scope requires committee definition. |
| `NoRedistribution` | Onward redistribution of supplied content is prohibited under legitimately applicable terms. |
| `NoRenewal` | Renewal is not permitted. |
| `NoTextDataMining` | Text and data mining is prohibited under legitimately applicable terms. |
| `ReturnInOriginalPackaging` | The supplied protective packaging must be reused for return. |
| `ShipItemsIndividually` | Each physical item of this transaction must be packaged separately from every other physical item of this transaction. This alone does not prohibit consolidation with other transactions. |
| `ShipSeparately` | Physical material for this transaction must not be consolidated in a package with material from other transactions. |
| `SpecialHandlingRequired` | Special handling is required; communicate specific instructions separately when needed. |
| `TrackedReturnRequired` | The return shipment must be trackable. |

Digital-use restrictions communicate legitimately applicable obligations; they do not grant rights to a supplier, establish authorization or override applicable law, permissions or exceptions. The scope of the four digital-use terms requires committee review. `ShipSeparately` and `ShipItemsIndividually` express independent packaging restrictions and may be combined when applicable.

### LostReason

Source: lostDamaged.md and shippingTracking.md.

New open-code list.

| Value | Proposed definition |
|---|---|
| `DeclaredLostAtCustoms` | Item declared lost during customs processing. |
| `LostAtRequestingAgency` | Item lost at the requesting agency. |
| `LostAtSupplyingAgency` | Item lost at the supplying agency. |
| `LostByPatron` | Item reported lost by the patron. |
| `LostInTransit` | Item lost during transportation. |
| `Other` | Another reason for loss. |
| `OverdueNotReturned` | Loss declared following failure to return an overdue item. |

### PublicationType

Source: ebookLending.md.

| Value | Proposed definition |
|---|---|
| `EBook` | Book in electronic form, including downloadable or remotely hosted electronic books. The resource category is independent of service type, delivery format and access technology. |

### ReasonUnfilled

Source: conditionals.md.

| Value | Proposed definition |
|---|---|
| `ConditionsExpired` | Conditional negotiation ended because the applicable proposal expired. |
| `ConditionsRejected` | Conditional negotiation ended because the applicable conditions were rejected. |

### ReviewReason

Source: broker.md.

New open-code list.

| Value | Proposed definition |
|---|---|
| `CheckedOut` | Material is currently on loan. |
| `ConditionsExpired` | Conditional negotiation expired. |
| `LateResponse` | Response received outside the applicable review interval. |
| `NonCirculating` | Material is unavailable for circulation. |
| `NotOnShelf` | Candidate supplier could not locate the item on the shelf. |

These five values are illustrative candidates for the optional reviewReason within supplierReviewInfo. A review reason is not a fulfillment status. In particular, AgedOut is a closed review outcome, not an application error or an open review reason.

The consolidated candidate contains 182 default values across 19 lists, including 33 proposed additions (32 from the functional drafts and one from the New Zealand submission). Two New Zealand values are proposed for removal from the candidate default set but remain in the registry as historical records. Two previously registered additions remain separate. The section-specific New Zealand alternative is not included in these default counts.

## Annex B (informative) — Illustrative use and compatibility

The following XML snippets use the existing message vocabulary and the proposed open-code values. They are fragments of messages, not complete message instances. The prefix ill denotes the ISO 18626 message namespace applicable to the enclosing message.

### B.1 Default publication type

A request for an electronic book may identify the publication type independently of the item format and service type:

~~~xml
<publicationType>EBook</publicationType>
~~~

This example assumes agreement on the proposed default vocabulary. It does not establish whether the requested service is a Copy or Loan.

### B.2 Explicit scheme identity

A supplier communicating a restriction from a separately governed archive vocabulary may use:

~~~xml
<loanCondition ill:scheme="https://example.org/archives/handling/1">
    ReadingRoomSupervision
</loanCondition>
~~~

The receiving agency cannot infer the meaning of this example value from its spelling alone. If the restriction is binding, it cannot silently accept the condition without understanding and being able to honor it.

### B.3 Different vocabulary versions

A partner that supports the earlier New Zealand section-specific values may continue to interpret their historical meanings. A partner supporting the proposed general code may communicate that code where applicable to the exchange. A receiver cannot presume that the transition from a section-specific code to a general compliance code is a lossless conversion of the original assertion.

### B.4 Brokered communication

A transparent network may communicate a recognized open review reason such as CheckedOut. A different network may communicate a scheme-qualified local review reason. A broker that does not interpret that reason can forward it without manufacturing an aggregate fulfillment status or treating it as a processing error.

## Annex C (informative) — Committee decisions and validation

### C.1 Outstanding decisions

- Agree CILLT's mandate, publication mechanism, review responsibilities and the process for external submissions.
- Approve the registry format, scheme URI conventions, version identity and treatment of legacy values whose metadata is incomplete.
- Decide whether to adopt the preferred New Zealand general-compliance proposal or its mutually exclusive section-specific alternative.
- Review definitions, spellings and scope of all proposed additions, especially the digital-use restrictions and illustrative ReviewReason values.
- Define a DamageType vocabulary and determine which lost, damaged, repair or replacement charge categories require standardization.
- Determine whether NoRecall, link delivery and common network identifier codes require new standardized values.
- Review structured notification reasons (including DelayedAtCustoms), and the error-code vocabulary in the error-handling work.
- Determine how implementer profiles represent supported vocabulary versions, partial support and community-specific capability.
- Reconcile earlier XML examples to canonical case-sensitive values; retain explicit private-scheme identifiers for local examples.

### C.2 Implementation tests

The registry package should be tested for structural validation, uniqueness of vocabulary names and values, preservation of prior definitions, reproducible generation of the reference XSD, and rejection of values outside the particular reference enumeration being tested. Proposed and deprecated values must be correctly distinguished in publication artifacts. The mutually exclusive New Zealand proposals must remain separate.

Protocol conformance tests should additionally cover a recognized default value, an explicitly qualified historical value, a recognized private scheme, an unfamiliar but structurally valid informational value, an unrecognized binding condition, case-sensitive value handling, preservation through a transparent broker, and an endpoint representing agencies with different supported vocabulary versions. These tests are distinct from registry validation.

The candidate registry and generated reference XSD have been validated with lxml. This does not constitute integrated protocol conformance testing.
