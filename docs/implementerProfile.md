# Implementer profiles

**ISO 18626:2027 — Working draft v0.3, 30 December 2026**  
**Status:** Sections 1–10 are proposed normative text. Annexes A–B are informative. The committee has agreed to implementer profiles in principle. This document proposes the message structures and capability representation; the core XSD has not yet been amended.

**Companion examples:** [implementerProfileMessageChains.md](implementerProfileMessageChains.md).

## 1 Scope

An implementer profile SHALL describe the capabilities of an implementation in an identified agency and, where applicable, network context. It communicates which operations, information, exchange mechanisms and supporting vocabularies the implementation supports.

This standard specifies the exchange of profile information. It does not prescribe supplier selection, patron eligibility, local circulation automation, loan periods, fee schedules, licensing policy or the internal configuration of an integrated library system. An implementation MAY publish standing deflection policies to assist partner selection. Such publication does not make those policies part of the transaction state machine.

A profile SHALL NOT constitute acceptance of a Request or condition set, a commitment to fulfill a particular request, authorization to disclose patron information, proof of identity, financial commitment or a guarantee that material is available. The transaction, authentication and authorization requirements remain applicable.

## 2 Profile retrieval and addressing

### 2.1 Message model

The same ISO18626Message envelope, protocol namespace and core XSD SHALL be used for two additional message types:

| Message | Purpose |
|---|---|
| implementerProfileRequest | Request the profile applicable to an identified agency or network. |
| implementerProfileResponse | Return the applicable complete profile or explicitly communicate its unavailability. |

A profile message MAY be exchanged through the same endpoint as ILL transaction messages. A dedicated profile endpoint MAY also be deployed. The standard SHALL NOT require a separate endpoint solely to retrieve a profile.

A profile exchange is not an ILL transaction. A requestingAgencyRequestId, supplyingAgencyRequestId, conditionSetId or ILL fulfillment status SHALL NOT be required for a profile exchange. The exchange SHALL use the common message identification and correlation mechanism. Each logical message SHALL have its own messageId; a response SHALL contain inReplyTo identifying its request. Retransmissions SHALL conform to the common message identification requirements.

### 2.2 Profile message structure

Both messages use the following header, in the listed order. The requestingAgencyId and supplyingAgencyId retain their orientation in the response: they identify the agency requesting a profile and the addressed profile subject, respectively; they do not assert the borrowing and lending roles of a future ILL transaction.

| Element | Occurrence | Semantics |
|---|---|---|
| header | Mandatory | Profile exchange header. |
| header/supplyingAgencyId | Mandatory | Agency or network whose profile is requested, using type_agencyId. |
| header/requestingAgencyId | Mandatory | Agency or network requesting the profile, using type_agencyId. |
| header/requestingNetworkId | Optional | Requesting side's network context where applicable. |
| header/supplyingNetworkId | Optional | Network context for the addressed profile where applicable. |
| header/timestamp | Mandatory | Message creation timestamp. |
| header/messageId | Mandatory | Identity of this logical message. |
| header/inReplyTo | Mandatory in response; omitted in initial request | Identifies the profile request. |
| extensions | Optional | Existing extension mechanism, if present at message level. |

A response SHALL contain exactly one of the following after its header:

| Element | Occurrence | Semantics |
|---|---|---|
| implementerProfile | Mandatory for an available profile | Complete applicable profile in the requested scope. |
| profileUnavailable | Mandatory when no applicable profile can be provided | Explicit indication that the requested profile is unavailable; MAY contain a note. |

The proposed profileUnavailable response is a discovery outcome, not a fulfillment state or a replacement for the authenticated protocol error mechanism. Invalid messages, unauthorized access and processing failures SHALL be handled under the applicable security and error-handling requirements. The exact error contract remains subject to the error-handling sprint.

### 2.3 Scope of an exchange

The agency and network identifiers SHALL reuse the broker amendment's scheme/value mechanism and type_agencyId. An agency identifier SHALL NOT be assumed globally unique without its assigning context.

| Addressed agency | Supplying network identifier | Requested scope |
|---|---|---|
| Institution | Omitted | Direct participation profile of that institution. |
| Institution | Present | Profile for that institution in the specified network. |
| Network | Same network identifier | Network-level profile for exchanges addressed to that network. |

A shared endpoint MAY represent multiple agencies and networks. It SHALL NOT return the capabilities of the hosting platform as though they were the applicable profile of every agency. It SHALL NOT silently substitute an unrelated institution or network profile. An unavailable institution-specific profile SHALL NOT imply that the network is incapable of selecting or supplying from that institution.

Where an institution participates in more than one network or community, the applicable profile SHALL be determined using the addressed agency identifier and network identifier, including their assigning schemes. A vendor platform name or common institutional identifier SHALL NOT alone establish the applicable network profile. The same institution MAY have a distinct member identifier in each network. An alternateAgencyId SHALL identify the same institution but SHALL NOT, by itself, assert membership, authorization or capabilities in the alternate identifier's network. A shared endpoint MAY distinguish addressed members using the message header; a tenant-specific endpoint MAY additionally identify the institution through its configured endpoint. In both cases, the addressed agency and network SHALL remain identifiable in the message and SHALL be consistent with the endpoint's authorized scope.

The profile's agencyInfo SHALL identify its subject and, where applicable, its network context consistently with the response header. An implementation MAY maintain shared internal profile templates but SHALL return the effective complete profile for the requested scope. The standard does not define profile inheritance, an aggregate union of all library capabilities, or a directory of all members.

### 2.4 Access, freshness and legacy implementations

Profile retrieval SHALL comply with the applicable authentication and authorization requirements. Trusted enrollment configuration or independently established security metadata MAY be used to discover authentication requirements before the first authenticated exchange. An unauthenticated discovery document SHALL NOT establish trust or bypass a receiving endpoint's security requirements. A profile SHALL NOT disclose credentials, private keys, access tokens or patron records.

The receiving implementation MAY cache profiles according to their published metadata and local refresh policies. A later profile SHALL NOT retrospectively alter established transaction obligations. An unavailable or unverified profile, or an unsupported profile message in an earlier protocol edition, SHALL NOT be treated as a complete profile containing no capabilities.

A complete profile SHALL describe only the applicable scope. If that scope cannot be disclosed, the response SHALL indicate unavailability rather than issuing an incomplete profile that could cause omission to be misinterpreted as lack of support. No mandatory profile refresh interval is introduced.

## 3 Profile structure and occurrence

The proposed ordered profile structure is:

| Element | Occurrence | Purpose |
|---|---|---|
| profileInfo | Mandatory | Profile identity, version and freshness. |
| agencyInfo | Mandatory | Profile subject, network, alternate identifiers and institutional contact details. |
| implementationInfo | Mandatory | Application identity, supported protocol editions and endpoint information. |
| authenticationInfo | Mandatory | Security mechanisms and applicable discovery metadata. |
| communityProfile | Optional, repeatable | References to established community agreements or profiles. |
| borrowingCapabilities | Optional | Copy and/or Loan workflows as requesting agency. |
| lendingCapabilities | Optional | Copy and/or Loan workflows as supplying agency. |
| transferCapabilities | Optional | Incoming and/or outgoing transfer capabilities. |
| bibliographicCapabilities | Conditionally mandatory | Bibliographic matching and accepted identifiers where requests are exchanged. |
| deliveryCapabilities | Conditionally mandatory | Delivery channels and accepted representations for each declared fulfillment workflow. |
| ebookCapabilities | Conditionally mandatory, repeatable | Electronic book loan capabilities and access technologies. |
| shippingCapabilities | Conditionally mandatory, repeatable | Physical shipment and return capabilities. |
| financialCapabilities | Conditionally mandatory, repeatable | Monetary, billing and settlement capabilities. |
| patronCapabilities | Mandatory for resource-sharing workflows, repeatable | Patron representation, data requirements and retention. |
| dataRetentionSchedule | Optional, repeatable | Retention of other data, such as closed transaction history. |
| requestRequirements | Optional, repeatable | Additional interoperability requirements for ordinary requests. |
| conversionCapabilities | Optional | Supported conversion directions and linked retry workflows. |
| undoCapabilities | Conditionally mandatory, repeatable | Supported reversible events where Undo is declared. |
| brokerCapabilities | Conditionally mandatory | Network selection and disclosed broker capabilities, where brokerage is supported. |
| openCodesSupported | Conditionally mandatory | Supported open-code schemes/values not already declared in dedicated fields. |
| extensionsSupported | Optional, repeatable | Supported extension identities and contexts; required if extension support is advertised or required. |
| deflectionPolicies | Optional | Published standing service exclusions. |
| extensions | Optional | Extension framework for additional profile content. |

A supporting section SHALL be present when another declaration depends upon its information. An empty section SHALL NOT establish support. A profile SHALL contain at least one supported workflow or identify the network/broker services it provides. Implementation-only metadata SHALL NOT be interpreted as a profile declaring all resource-sharing services supported.

### 3.1 Profile information

| Element | Occurrence | Semantics |
|---|---|---|
| profileId | Mandatory | Stable nonblank identifier of the profile in the issuing context. |
| profileVersion | Mandatory | Version of the profile content, distinct from software and protocol versions. |
| lastUpdated | Mandatory | Date of most recent profile revision. |
| validUntil | Optional | Date and time after which the advertised profile is no longer asserted current. |

The issuer SHALL change profileVersion when the effective profile content changes. A reference to an established community profile MAY include its profileURI and profileVersion. Community profile adherence SHALL NOT substitute for the effective implementation's supported capabilities.

### 3.2 Agency and implementation information

agencyInfo SHALL contain agencyId (mandatory) and name (mandatory). networkId SHALL be present for a network-scoped profile. alternateAgencyId MAY be repeated and SHALL identify the same subject. Institutional email and physicalAddress MAY be communicated; physicalAddress is repeatable and SHALL reuse type_physicalAddress. Published institutional addresses SHALL NOT supersede transaction-specific delivery or return instructions.

implementationInfo SHALL contain softwareName (mandatory), protocolVersion (mandatory, repeatable) and endpoint (mandatory, repeatable for receiving implementations). vendor and softwareVersion are optional. Each endpoint SHALL be applicable to the identified profile and security requirements. The profile exchange's envelope version is separate from the versions advertised for future transactions. Support for a legacy edition SHALL NOT imply support for 2027-only operations within a legacy exchange.

## 4 Workflow capability declarations

### 4.1 Workflow profiles

The borrowingCapabilities and lendingCapabilities sections each contain optional copy and loan profiles. Presence of a populated copy or loan profile declares support for the corresponding ordinary service. The presence of both does not by itself declare support for CopyOrLoan requests or conversion.

The fifth profile, TransferRequest, identifies management transfer capabilities rather than an additional service type.

Each enabled copy or loan profile SHALL declare supported service levels and refer to at least one applicable delivery channel. It SHALL conform to applicable mandatory core protocol behavior regardless of optional capability declarations.

### 4.2 Capability type

The proposed shared capability type has two values:

| Value | Semantics |
|---|---|
| Supported | Functionality is enabled and can be performed in the declared context. |
| SupportedNotNormallyUsed | Functionality is enabled and can be processed in the declared context, but it is not ordinarily initiated or used under the applicable exchange arrangements. |

An implementation SHALL NOT advertise a disabled or unprocessable capability as SupportedNotNormallyUsed. Omission of an optional capability or capability section in a complete applicable profile SHALL signify unsupported functionality in that scope. Disabled capabilities SHALL be omitted; no False or Unsupported value is necessary.

The omission of a conditionally mandatory supporting section SHALL constitute an incomplete, nonconforming profile, not a valid way of declaring that dependency unsupported. The absence of an advertised optional capability SHALL NOT excuse an implementation from mandatory core protocol behavior, including handling mandatory messages or returning the required rejection when applicable.

Profiles communicate interoperability capabilities rather than individual closed status values as discretionary switches. A status or action required by an enabled workflow SHALL retain its normative semantics.

### 4.3 Candidate workflow elements

The following matrix identifies candidate optional capability elements and their applicability. A check indicates an applicable declaration, not a mandate to enable the feature. Baseline transactions and mandatory responses are governed by the core standard, not this checklist.

| Element | Borrowing Copy | Borrowing Loan | Lending Copy | Lending Loan |
|---|:---:|:---:|:---:|:---:|
| copyOrLoan | Yes | Yes | Yes | Yes |
| cancellation | Yes | Yes | Yes | Yes |
| expectToSupply | Yes | Yes | Yes | Yes |
| willSupply | Yes | Yes | Yes | Yes |
| renewal | — | Yes | — | Yes |
| recall | — | Yes | — | Yes |
| holdReturn | — | Yes | — | Yes |
| shippedForward | — | Yes | — | Yes |
| received | Yes | Yes | Yes | Yes |
| shippedReturn | — | Yes | — | Yes |
| conditionalNegotiation | Yes | Yes | Yes | Yes |
| counterProposal | Yes | Yes | Yes | Yes |
| multiVolume | — | Yes | — | Yes |
| partialFulfillment | — | Yes | — | Yes |
| partialReturn | — | Yes | — | Yes |
| lost | — | Yes | — | Yes |
| declaredLost | — | Yes | — | Yes |
| damaged | — | Yes | — | Yes |
| found | — | Yes | — | Yes |
| claimReturned | — | Yes | — | Yes |
| replacementManagement | — | Yes | — | Yes |
| financialReconciliation | Yes | Yes | Yes | Yes |
| humanCommunication | Yes | Yes | Yes | Yes |
| undo | Yes | Yes | Yes | Yes |
| correctedDelivery | Yes | — | Yes | — |

For a borrowing workflow, supported behavior includes the applicable requesting-agency operation and processing of its corresponding supplier messages. For a lending workflow it includes the corresponding supplying-agency operation and incoming requester messages. A declaration SHALL NOT be interpreted as support for a semantically inapplicable action by the wrong agency.

Multiple-volume/issue copy scope is distinct from the multi-volume physical loan lifecycle. No partial copy completion state is proposed here. The existing MultipleItemRequest subtype and applicability of copy scope capabilities remain subject to the consolidated workflow review.

### 4.4 Applicability references

Supporting declarations SHALL identify their applicable workflow using workflowRef, repeatable where the same capability applies to more than one workflow.

| workflowRef | Referenced profile |
|---|---|
| BorrowingCopy | borrowingCapabilities/copy |
| BorrowingLoan | borrowingCapabilities/loan |
| LendingCopy | lendingCapabilities/copy |
| LendingLoan | lendingCapabilities/loan |
| TransferRequest | transferCapabilities |

A reference SHALL identify a declared workflow. A transfer declaration SHALL retain its own incoming/outgoing and service type qualifications; a TransferRequest reference SHALL NOT imply support for every transfer direction or underlying service.

A delivery channel has a profile-local channelId. Supporting declarations MAY further limit their applicability using deliveryChannelRef. A workflow capability element MAY carry an optional ill:deliveryChannelRef attribute where support is limited to a particular channel declared for that workflow. Such a capability MAY be repeated for different channels. An unqualified capability applies across the applicable delivery channels of that workflow; an omitted capability for a channel not covered by any declaration signifies unsupported. Overlapping contradictory declarations SHALL NOT be published. This optional channel qualification is a candidate structural refinement for committee review; the underlying workflow choices remain unchanged.

Common endpoint, identity and authentication information need not be repeated per workflow. Supporting information SHALL NOT be inferred to apply to a workflow merely because it is supported for another workflow.

## 5 Supporting capabilities

### 5.1 Bibliographic matching

bibliographicCapabilities SHALL describe the identification and matching mechanisms supported for the applicable workflows. It uses workflowRef and repeatable bibliographicRecordIdentifierCode and bibliographicItemIdentifierCode declarations using the existing open-code mechanism. A localBibliographicIdentifiers capability MAY declare scoped supplier record identifiers; bibliographicMetadataMatching MAY declare matching without a known record identifier.

Optional, repeatable bibliographicMatchInfo SHALL reuse the broker matchingAlgorithm identifier. A matchKey SHALL NOT be supplied in a profile without a particular bibliographic exchange; the profile advertises the algorithm rather than the key. Linked-data matching MAY be identified using linkedDataIdentifierSupported (repeatable scheme-qualified value). BIBFRAME Work and Instance identifiers and other RDF resources SHALL NOT be treated as equivalent solely because they are URIs. The profile does not implement a locate algorithm, prescribe deduplication rules or imply that a bibliographic match establishes availability.

### 5.2 Delivery and download

deliveryCapabilities SHALL contain one or more deliveryChannel entries, each containing:

| Element | Occurrence | Purpose |
|---|---|---|
| channelId | Mandatory | Unique identifier within profile. |
| workflowRef | Mandatory, repeatable | Applicable workflow(s). |
| deliveryMethodSupported | Mandatory | Existing DeliveryMethod scheme/value. |
| publicationTypeSupported | Mandatory, repeatable | Supported publication categories for this channel. |
| itemFormatSupported | Mandatory, repeatable | Supported material formats for this channel. |
| downloadMethodSupported | Conditionally mandatory, repeatable | Retrieval mechanisms supported when the channel requires electronic download. |
| mimeTypeSupported | Conditionally mandatory, repeatable | Supported electronic object media types where the exchange transfers or retrieves files. |
| maximumObjectSize | Optional | Supported maximum object size in bytes (positive integer). |

A channel describes a compatible combination of its method, resource categories, formats and applicable transport parameters. Where a combination is unsupported, distinct channel entries SHALL be used rather than an undifferentiated list implying all combinations work. A borrowing channel describes receipt or retrieval; a lending channel describes provision. A common declaration MAY reference both where the advertised combinations are supported.

DeliveryMethod identifies the means of delivery communicated in a transaction. DownloadMethod identifies the mechanism by which the electronic object can be retrieved. For example, a URL delivery channel may support HTTPS download. Download methods SHALL NOT be inferred solely from support for a delivery method. A link that provides hosted reading without transferring a file does not require a file MIME declaration solely because the URL is communicated.

DownloadMethod is a proposed open-code vocabulary; scheme-qualified example values may be used until standardized. MIME types are media type identifiers and SHALL NOT of themselves indicate service type, DRM protection or the right to access material.

A declared copy or loan SHALL have at least one applicable delivery channel. A physical delivery channel SHALL have applicable physical institutional contact/address information or documented transaction-specific addressing mechanisms. The profile does not supersede addresses communicated with individual transactions.

### 5.3 Ebook capabilities

Electronic book lending SHALL use Loan, with publicationType EBook where specifically requested; no new service type is introduced.

A declared ebook loan channel SHALL have an applicable ebookCapabilities declaration. Such declarations contain workflowRef, deliveryChannelRef, protectedEbooks and/or unprotectedEbooks (capability type), optional repeatable drmSupported (scheme/value), and applicable accessCredentialSupported, printingLimitSupported, copyingLimitSupported and earlyReturnSupported capabilities. A protected workflow SHALL identify its supported protection or access mechanisms; no particular DRM technology is mandatory.

Renewal and recall capability declarations SHALL be interpreted in the applicable loan/channel context under Section 4.4. An ebook-specific early return reports an applicable authorized business event, not a file deletion operation. The profile SHALL NOT disclose access credentials or infer a right to lend from DRM support.

### 5.4 Physical shipping and tracking

shippingCapabilities contains workflowRef, optional deliveryChannelRef, and applicable trackingNumber, multiplePackages, itemLevelInsurance, alternateDeliveryAddress, prepaidShippingLabel and separateShipment capabilities. returnMethodSupported is repeatable and SHALL be present for applicable physical loans; it uses the existing delivery method vocabulary. A return capability is not a confirmation that a particular shipment was returned.

Descriptions of item-level coverage SHALL remain distinct from package composition. Support for insurance or separate shipment SHALL NOT establish a coverage amount or binding condition for a particular transaction.

### 5.5 Financial and business vocabulary

financialCapabilities SHALL identify applicable workflowRef values. It contains currencySupported (repeatable ISO 4217 values), billingMethodSupported and paymentMethodSupported (repeatable open codes), and applicable prepayment, financialAdjustments, waivers and refunds capability declarations.

Currency support SHALL be disclosed wherever monetary terms may be communicated, even if detailed financialInfo reconciliation is not supported. Where financial obligations or settlement mechanisms are supported, the relevant currencies, billing methods and payment methods SHALL be published. A declaration SHALL NOT establish a particular charge, conversion rate, accepted condition or outstanding balance.

Supported copyright compliance values SHALL be declared for the relevant copy workflows where such assertions are exchanged. Service levels are published within their applicable workflow. The registry's scheme/value mechanism SHALL be reused for these and other open-code values. Dedicated declarations of currencies, formats, publication types, service levels, delivery methods and settlement methods SHALL NOT require redundant declarations under openCodesSupported.

### 5.6 Patron capabilities and retention

An implementer profile MAY describe the patron information required, supported or prohibited by an implementation within a specified exchange context. The declaration of such capabilities SHALL NOT of itself authorize the disclosure of patron information. The exchange SHALL be limited to information necessary for the applicable service and permitted under the established arrangements between participating agencies.

patronCapabilities SHALL identify the applicable workflowRef and MAY further identify a deliveryChannelRef. The representation of a patron, the creation of a local record and the information exchanged SHALL be treated as distinct matters.

| Element | Occurrence | Purpose |
|---|---|---|
| supportedPatronModel | Mandatory, repeatable | Institutional, Pseudonymous or IdentifiedPatron. |
| patronRecordCreation | Optional | Capability to create a patron-specific representation in the supplying ILS. |
| patronRecordReuse | Optional | Capability to reuse such a representation. |
| requiredPatronElement | Optional, repeatable | Required fields, which imply support for them. |
| supportedPatronElement | Optional, repeatable | Additional supported fields. |
| prohibitedPatronElement | Optional, repeatable | Fields that SHALL NOT be sent under the declared requirements. |
| directPatronDelivery | Optional | Support for direct delivery to a patron. |
| dataRetentionSchedule | Conditionally mandatory, repeatable | Applicable patron information retention schedules. |

The model Institutional signifies that the requesting agency represents the patron without requiring individual patron data. A Pseudonymous model uses a scoped opaque identifier; it does not necessarily establish that data is anonymous. IdentifiedPatron supports communicating relevant identifying information. Virtual patron records MAY be created under either a pseudonymous or identified model; virtual record creation is not itself a disclosure model.

Patron element declarations SHOULD identify the existing patronInfo fields or an explicitly identified extension. The same field SHALL NOT be both required and prohibited in the same scope. The profile SHALL NOT contain actual patron records or credentials. The protocol does not introduce patron creation, update or deletion messages.

Where an implementation receives, retains or creates patron-specific information, the applicable implementer profile SHALL disclose the data retention schedules governing that information. Where different categories of patron information are subject to different retention schedules, those schedules SHALL be communicated separately. An implementation SHALL NOT infer authorization to disclose patron information solely from the publication of a data retention schedule.

The reusable dataRetentionSchedule type comprises dataCategory (mandatory), retentionTrigger (mandatory), retentionPeriod (mandatory for finite retention), disposition (mandatory), optional policyURL and optional note. dataCategory and retentionTrigger use governed vocabularies to be finalized. Examples of categories include PatronIdentifier, PatronContactInformation, VirtualPatronRecord, PatronTransactionAssociation and PatronMessageLog. Possible triggers include TransactionCompleted, FulfillmentAndFinancialClosure and LastAssociatedTransactionCompleted. Duration SHALL be expressed as xs:duration; the value SHALL be nonnegative. Zero signifies immediate disposition at the stated trigger.

| Disposition | Semantics |
|---|---|
| Delete | Delete information after the stated retention period. |
| Anonymize | Remove the association with an identifiable patron after the stated period. |
| RetainIndefinitely | No defined retention expiry; retentionPeriod is omitted. |

Exceptions affecting the advertised schedule SHALL be described where applicable. The absence of a schedule SHALL NOT imply immediate deletion. Communication of a retention schedule SHALL NOT constitute a protocol instruction to another agency to delete, anonymize or otherwise modify its information.

The same type MAY be used outside patronCapabilities for other categories such as ClosedTransaction records. Retention of transaction history SHALL NOT be interpreted as permission to retain the patron association for the same period.

## 6 Transfer and additional requirements

### 6.1 Transfer profiles

transferCapabilities contains optional outgoingTransfer and incomingTransfer blocks. At least one SHALL be present where transfer support is advertised. Each direction contains repeatable serviceTypeSupported (Copy or Loan), and applicable repeatable originatingActionSupported (Received, ShippedReturn, Notification) using the existing action vocabulary. A ShippedReturn declaration applies to actual physical return dispatch, not a digital copy. Supported originating-system actions SHALL NOT transfer management authority back to the originating system.

A transfer profile describes a management handoff, not a commitment to fill an individual request. Conditional, financial, renewal, recall and Undo management of the transferred transaction remain under the managing system where applicable. TransferRequest does not introduce other originating-system management actions.

### 6.2 Requirements for acceptance and automation

requestRequirements and incomingTransfer MAY communicate additional interoperability requirements using a reusable requirement type. Each entry identifies the required core element by canonical slash-separated name path relative to the message element (not executable XPath), or the required extension by namespace, rootElement and extensionVersion. A requirement SHALL identify whether it is required for acceptance or automation, using requirementPurpose Acceptance or Automation. Additional applicability SHALL be specified where necessary using workflowRef, serviceType or documented applicable conditions.

Optional automationRequirements MAY contain missingInputHandling indicating supported behavior when a necessary automation input is absent: Derive, ManualReview or Reject. The behavior SHALL NOT override applicable protocol or extension validation rules. In particular, an unsupported mustUnderstand extension SHALL NOT be silently ignored or accepted for manual processing instead of applying its mandatory processing rules. Derive or ManualReview do not constitute transfer acceptance by themselves. No new fulfillment status or rota representation is introduced.

## 7 Conversion, Undo and broker capabilities

### 7.1 Request conversion

conversionCapabilities contains repeatable conversion entries, each with workflowRef identifying the original workflow, optional deliveryChannelRef, targetServiceType, optional targetPublicationType, targetItemFormat and alternativeEdition, and at least one of conditionalConversion or linkedRetry (capability type).

Each declared direction SHALL stand independently. A declaration of both original and target service capabilities SHALL NOT imply conversion support. Conditional conversion within an original transaction and linked retry are distinct workflows. The applicable original, accepted and fulfilled request scopes SHALL remain distinguishable. Whether linked retry is generated manually or automatically is local functionality and need not be disclosed. A retry SHALL retain its own new transaction identity and applicable predecessor correlation.

### 7.2 Undo and corrected delivery

Where undo is advertised within a workflow, undoCapabilities SHALL identify its workflowRef and, where applicable, deliveryChannelRef, and contain repeatable undoEventSupported identifying eligible types of reversal. Candidate values include CopyFulfillment, LoanDispatch, ElectronicLoanFulfillment, Receipt and ReturnDispatch. Final allowable events remain subject to the Undo amendment's committee review. Advertisement SHALL NOT imply that every instance of a particular event can be reversed. Eligibility, consent, proposal expiration and authoritative application remain governed by the Undo workflow.

CorrectedDelivery is separately advertised as correctedDelivery within applicable copy workflows. Support for corrected delivery without reopening SHALL NOT imply support for Undo or reopening of a completed transaction. Undo does not reverse a financial obligation by itself.

### 7.3 Broker capabilities

brokerCapabilities SHALL describe the network services actually offered in the applicable scope. It contains workflowRef where applicable and optional supplierReviewInfo, reportedStatusInfo, scopedStatusRequest, scopedNotification, supplierReviewInterval and lateResponseHandlingSupported declarations. The supported scope types Institution and Network MAY be declared in repeatable scopeTypeSupported where scoped messages are supported. Review interval support describes ability to process the existing interval, not a new expiration clock; late response behavior uses Reject and/or Notify. A profile SHALL NOT permit an aged-out supplier to initiate fulfillment under an expired opportunity.

Opaque and transparent disclosure follow the existing broker semantics. Separate declarations of supplierReviewInfo and reportedStatusInfo express which information can be exchanged; a new broker mode or fulfillment state SHALL NOT be introduced. Actual supplier identification upon fulfillment and authoritative status reporting remain mandatory. A published network capability does not imply that every member supports it.

## 8 Security, vocabularies and extensions

### 8.1 Authentication

authenticationInfo SHALL describe supported sendingModel and accepted receivingModel values and the security policy applicable to the endpoint. The authentication amendment's mandatory sending support for OAuth and PKI, receiving support for at least one, and optional OpenID Federation remain applicable. The candidate profile identifies the models as OAuth2, PKI and OpenIDFederation.

oauthInfo and pkiInfo SHALL be supplied as applicable to describe relevant grant and client-authentication types, token and audience requirements, trust arrangements, credential formats, signing algorithms and trusted metadata. federationInfo SHALL be provided when federation support is declared. Required combinations of mechanisms and (where applicable) enrollment/representation restrictions SHALL be described. Discovery data SHALL NOT relax security policy or establish trust by itself.

The detailed security field vocabulary remains subject to reconciliation with the authentication amendment's open technical decisions. No private credentials SHALL be published.

### 8.2 Open codes

openCodesSupported contains one or more codeList entries for vocabularies not already declared in dedicated capability elements. Each entry contains name, optional explicit scheme, applicable workflowRef where applicable, and either supportedValue (repeatable) or allValuesSupported (Supported). The latter declares support for the identified *versioned* scheme, not future values or privately qualified schemes. A proprietary scheme SHALL be explicitly identified. An omitted scheme denotes the applicable default vocabulary; allValuesSupported SHALL NOT be used without explicit scheme identity.

Dedicated supported-value fields already constitute capability declarations, so redundant codeList entries are not required. An implementation SHALL NOT contradict a dedicated declaration with a general open-code declaration. In particular, the applicable currencies, service levels, publication types, formats, delivery and download methods, and billing/payment methods SHALL be discernible for each relevant workflow.

CopyrightCompliance may be declared here by list and applicable workflow or by copyrightComplianceSupported within a copy workflow; choose one representation for any particular scope. For this first candidate the examples use the dedicated copy field. Support for a value does not establish compliance, acceptance of a binding condition or authorization to lend.

### 8.3 Extensions

extensionsSupported is repeatable. Each occurrence identifies an extension by namespace, rootElement and extensionVersion; messageContext is mandatory and repeatable. workflowRef MAY further restrict applicability, and schemaURI MAY identify the schema associated with the contract. Supported extension processing contexts SHALL be distinguishable from required extensions specified in a requestRequirements or incomingTransfer requirement. Advertising support SHALL NOT alter the processingLevel of an actual extension.

The existing extensions container MAY appear at the end of a profile or profile message. It SHALL use the existing processingLevel, extensionVersion and foreign payload structure. An extension SHALL NOT override core semantics, declare unsupported core operations mandatory, or conceal a binding requirement under an advisory processing level.

### 8.4 Deflections

deflectionPolicies MAY contain repeatable deflectionPolicy entries scoped by workflowRef and applicable material, delivery or service characteristics. A deflectionPolicy MAY identify publicationType, itemFormat or an applicable service constraint and provide a note or policyURL. Any additional machine-readable policy predicates MAY use an independently governed extension. An advertised deflection communicates a standing exclusion, not a real-time availability assessment. A recipient MAY use it for rota selection; interpretation and local compliance decisions remain its responsibility.

## 9 Profile completeness and application validation

The following minimum dependencies SHALL be verified:

| Declared functionality | Required supporting information |
|---|---|
| Copy or Loan workflow | Applicable service levels, bibliographic matching, delivery channel, patron capabilities and security metadata. |
| Electronic channel transferring files | Accepted MIME types; supported download methods when retrieval is required. |
| Ebook loan | Applicable ebook capabilities and protection/access support; no new service type. |
| Physical shipment | Applicable shipping/address support; physical loans require return method support. |
| Monetary terms | Applicable currency support; relevant billing/payment mechanisms where supported. |
| Financial reconciliation | Applicable financialCapabilities. |
| Patron-specific data handling | Applicable dataRetentionSchedule entries. |
| Undo | Applicable reversible event declaration. |
| Conversion or linked retry | Explicit source and target capability direction and supported method. |
| TransferRequest | Supported direction, service types, actions and known acceptance/automation requirements. |
| Required extension | Identified extension contract/version and support declaration. |
| Brokerage | Applicable broker capability and scope information. |

The core XSD SHALL validate message structure, types, order and occurrence. Applications SHALL validate capability references, scope, completeness, conditional requirements, code semantics, direction and compatibility. The declaration of support for an operation SHALL NOT imply unconditional acceptance of its use in every transaction. A complete applicable profile MAY be used to identify incompatible partners before submission. Profiles SHALL NOT override accepted transaction terms, authorization rules or the error processing contract.

## 10 Error handling and integration

An unavailable profile, expired profile, unsupported optional capability, incomplete supporting declaration and malformed profile message are distinct circumstances. None introduces an Error fulfillment status or an ILL transaction state. A well-formed request that cannot retrieve an applicable scope MAY receive profileUnavailable; authentication failures SHALL be rejected at the security boundary. The protocol-wide error handling amendment SHALL establish the applicable structured processing failure and confirmation contract, including appropriate correlation for profile messages.

An application SHALL NOT silently proceed with an operation requiring a known unsupported capability or assume that unavailable metadata establishes compatibility. The requesting agency or broker retains responsibility for determining partner eligibility, local fallback and manual processing.

---

## Annex A (informative) — Examples and source traceability

The companion implementerProfileMessageChains.md includes a fictional NYU request to The New School in PALCI, the same institution addressed directly, a network-scoped exchange, an unavailable-scope response, and member-scoped exchanges for The New School in Rapido and OCLC WorldShare ILL. The Rapido example illustrates a tenant-specific endpoint with the Alma institution code in the URL only, and ISIL as the agency identifier, consistent with the identification of borrowing partners in Rapido; the OCLC example illustrates a shared endpoint and an OCLC-qualified institution symbol. The same ISIL is used as the Rapido agency identifier and an alternate institutional identifier in OCLC. Network scope is separate from the institution identifier and from the endpoint tenant routing code. Each has a separately identified network scope and an independently declared effective capability set. All operational capabilities, network scheme URIs, endpoints, credentials metadata, profile versions, durations and contact/address uses are illustrative and not claims about deployed Alma, Rapido, OCLC, PALCI, NYU or The New School policies.

| Functional draft | Related profile sections |
|---|---|
| broker.md | Addressing, bibliographic matching, scope, review and reporting. |
| authenticationAndAuthorization.md | Transport security, delegated authority and discovery. |
| conditionals.md | Negotiation and counterproposals, supported condition vocabularies. |
| financials.md | Currency, billing, payment, adjustments and prepayment. |
| multivol.md | Multivolume loans, partial fulfillment and return. |
| lostDamaged.md | Incident reporting, recovery, replacement and financial obligations. |
| ebookLending.md | Ebook publication type, electronic channels, MIME types and access mechanisms. |
| shippingTracking.md | Shipping, return, insurance, labels and address requirements. |
| humanCommunication.md | Human communication support. |
| requestConversion.md | Direction-specific conditional conversion and linked retry. |
| transferRequest.md | Management transfer, target-specific requirements and originating actions. |
| undo.md | Reversible event scope and corrected delivery. |
| extensions.md | Namespace, root identity, version and processing rules. |
| openCodes/openCodes-2027.xml | Supported scheme/version/value declarations and defaults. |

The existing [Danish ISO 18626 profile for ILL transactions](https://biblstandard.dk/ill/dk/docs/Danish_ISO_18626_profile_for_ILL_transactions.htm), updated in 2017, provides an informative example of human-readable community arrangements. No historical Danish retention periods or legal requirements are imposed by this amendment.

## Annex B (informative) — Review and next schema work

1. Confirm the proposed profile header and profileUnavailable result grammar against the forthcoming general confirmation/error contract.
2. Adopt the shared Supported / SupportedNotNormallyUsed type and confirm representation of baseline versus optional workflow capabilities. Reconcile the capability list with the final core action/status rules.
3. Confirm workflowRef and the optional deliveryChannelRef refinement, including direction, scoped support and channel combinations.
4. Confirm candidate code lists: DownloadMethod, DRM/access technology, retention categories, triggers and dispositions, patron representation, eligible Undo events and requirement-purpose/missing-input behavior. These are not yet added to the open-code registry.
5. Resolve detailed authentication metadata and any outstanding mandatory security wire-profile decisions; do not silently weaken security.
6. Confirm whether allValuesSupported is useful and how default scheme revisions are resolved under openCodes.md; avoid duplicate declarations across the profile.
7. Confirm the common request requirements and additional transfer requirements, especially how conditional applicability is represented without prescribing a rota.
8. Add the two top-level messages and named reusable profile types to the core XSD. Validate profile structure using XSD 1.0 and application rules for conditional dependencies, scope and uniqueness.
9. Test direct, member-in-network and network-level exchanges; cross-network discovery of different profiles for the same institution at tenant-specific and shared endpoints; an unavailable profile; invalid references; a missing mandatory delivery section; scope-specific loan renewal; unsupported electronic file retrieval; incompatible patron retention expectations; and acceptance versus automation requirements.
10. Include profile failure, message correlation and legacy interoperability in the final error-handling review.

This working draft does not change the core XSD, open-code registry, functional documents or repository branch. The XML examples are syntax- and reference-checked candidate structures, not assertions of conformance to the existing XSD.
