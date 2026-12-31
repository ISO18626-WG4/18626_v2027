# ISO 18626 — Core elements and structures

**Target:** ISO 18626:2027  
**Reference:** Consolidated candidate (through error handling and implementer profiles)  
**Reference date:** 2026-12-30  
**Source XSD:** `ISO-18626-2027.xsd`  
**SHA-256:** `70e807a75ab9c0ae28cd2336480ade01c68cd4cc8fac5fccb7799b0f5875ccea`  
**Companion:** [core-messages.md](core-messages.md)

> Working reference, not an adopted standard. The schema grammar below is generated from the named source XSD. Applicable WG4 draft requirements determine message semantics and application-level conformance. Discussion topics not yet encoded in the schema are not included as implemented structures.

## Reading the reference

- Mandatory and Optional without Repeatable mean non-repeatable. Repeatable means more than one occurrence is permitted; Mandatory, repeatable means at least one occurrence is required.
- SEQUENCE is ordered. CHOICE selects one alternative per occurrence of that choice. Cardinalities on nested branches apply only when their containing branch is selected.
- A named type or global element reference resolves to its declaration; `xs:` denotes built-in XML Schema types. A global declaration does not itself prescribe occurrence within a message.
- XML spelling and case are preserved. Schema qualification rules apply to elements and attributes.
- XSD-valid does not necessarily imply protocol-conformant: authorization, actor ownership, identity, state, chronology, identifier correlation, financial and other cross-message semantics are application rules.

## 1. Scope and organization

All non-message global elements, named complex and simple types, and named model groups in the source schema are inventoried here. Inline local elements are shown beneath their enclosing declaration. The root envelope, nine message elements, six named header types and confirmationHeader are in [core-messages.md](core-messages.md). All remaining structures are grouped by subject. The closed codes and primitive restrictions are listed after the complex structures.

## 2. Agency identity, authentication and transaction identifiers

### `consortialId`

Declaration: element; XSD line 797.

```text
consortialId : type_agencyId
```

### `multipleItemRequestId`

Declaration: element; XSD line 952.

```text
multipleItemRequestId : xs:string
```

### `requestingAgencyId`

Declaration: element; XSD line 1037.

```text
requestingAgencyId : type_agencyId
```

### `supplyingAgencyId`

Declaration: element; XSD line 1310.

```text
supplyingAgencyId : type_agencyId
```

### `requestingAgencyRequestId`

Declaration: element; XSD line 1070.

```text
requestingAgencyRequestId : xs:string
```

### `supplyingAgencyRequestId`

Declaration: element; XSD line 1326.

```text
supplyingAgencyRequestId : xs:string
```

### `timestamp`

Declaration: element; XSD line 1340.

```text
timestamp : type_utcDateTime
```

### `timestampReceived`

Declaration: element; XSD line 1342.

```text
timestampReceived : type_utcDateTime
```

### `requestingAgencyAuthentication`

Declaration: element; XSD line 1028.

```text
SEQUENCE [Mandatory]
  accountId [Optional] : xs:string
  securityCode [Optional] : xs:string
```

### `type_agencyId`

Declaration: complexType; XSD line 1350.

```text
SEQUENCE [Mandatory]
  agencyIdType [Mandatory] : type_schemeValuePair
  agencyIdValue [Mandatory] : xs:string
  agencyIdUri [Optional] : xs:anyURI
```

## 3. Bibliography, publication and request scope

### `bibliographicInfo`

Declaration: element; XSD line 728.

```text
SEQUENCE [Mandatory]
  supplierUniqueRecordId [Optional] : xs:string
  title [Optional] : xs:string
  author [Optional] : xs:string
  authorId [Optional] : xs:string
  subtitle [Optional] : xs:string
  seriesTitle [Optional] : xs:string
  edition [Optional] : ref
  titleOfComponent [Optional] : xs:string
  authorOfComponent [Optional] : xs:string
  CHOICE [Optional]
    SEQUENCE [Mandatory]
      volume [Mandatory, repeatable] : ref
      issue [Optional] : xs:string
    issue [Mandatory] : xs:string
    requestedItems [Mandatory] : ref
  pagesRequested [Optional] : xs:string
  estimatedNoPages [Optional] : xs:string
  bibliographicItemId [Optional, repeatable] : ref
  sponsor [Optional] : xs:string
  informationSource [Optional] : xs:string
  bibliographicRecordId [Optional, repeatable] : ref
  bibliographicMatchInfo [Optional, repeatable] : ref
  extensions [Optional] : type_extensions
```

### `bibliographicItemId`

Declaration: element; XSD line 719.

```text
SEQUENCE [Mandatory]
  bibliographicItemIdentifierCode [Mandatory] : type_schemeValuePair
  bibliographicItemIdentifier [Mandatory] : xs:string
```

### `bibliographicRecordId`

Declaration: element; XSD line 760.

```text
SEQUENCE [Mandatory]
  bibliographicRecordIdentifierCode [Mandatory] : type_schemeValuePair
  bibliographicRecordIdentifier [Mandatory] : xs:string
```

### `edition`

Declaration: element; XSD line 855.

```text
edition : xs:string
```

### `volume`

Declaration: element; XSD line 1344.

```text
volume : xs:string
```

### `publicationInfo`

Declaration: element; XSD line 987.

```text
SEQUENCE [Mandatory]
  publisher [Optional] : xs:string
  publisherId [Optional] : xs:string
  publicationType [Optional] : type_schemeValuePair
  publicationDate [Optional] : xs:string
  placeOfPublication [Optional] : xs:string
  extensions [Optional] : type_extensions
```

### `requestedItems`

Declaration: element; XSD line 530.

Enumerates distinct requested bibliographic units in one request. Legacy flat volume/issue syntax remains available where permitted. A supplier may resolve a legacy range into explicit availableItems.

```text
SEQUENCE [Mandatory]
  requestedItem [Mandatory, repeatable] : type_bibliographicUnit
```

### `group_bibliographicUnit`

Declaration: group; XSD line 639.

Six optional-in-principle designations, at least one required by the XSD choice: volume, issue, number, part, supplement, chronology. The choice of first-present field is a structural technique, not a hierarchy. Simpler application-enforced nonemptiness is an open WG4 discussion.

```text
CHOICE [Mandatory]
  SEQUENCE [Mandatory]
    volume [Mandatory] : type_nonBlankValue
    issue [Optional] : type_nonBlankValue
    number [Optional] : type_nonBlankValue
    part [Optional] : type_nonBlankValue
    supplement [Optional] : type_nonBlankValue
    chronology [Optional] : type_nonBlankValue
  SEQUENCE [Mandatory]
    issue [Mandatory] : type_nonBlankValue
    number [Optional] : type_nonBlankValue
    part [Optional] : type_nonBlankValue
    supplement [Optional] : type_nonBlankValue
    chronology [Optional] : type_nonBlankValue
  SEQUENCE [Mandatory]
    number [Mandatory] : type_nonBlankValue
    part [Optional] : type_nonBlankValue
    supplement [Optional] : type_nonBlankValue
    chronology [Optional] : type_nonBlankValue
  SEQUENCE [Mandatory]
    part [Mandatory] : type_nonBlankValue
    supplement [Optional] : type_nonBlankValue
    chronology [Optional] : type_nonBlankValue
  SEQUENCE [Mandatory]
    supplement [Mandatory] : type_nonBlankValue
    chronology [Optional] : type_nonBlankValue
  chronology [Mandatory] : type_nonBlankValue
```

### `type_bibliographicUnit`

Declaration: complexType; XSD line 675.

```text
GROUP group_bibliographicUnit [Mandatory]
```

### `type_nonBlankValue`

Declaration: simpleType; XSD line 633.

```text
RESTRICTION : xs:string
  pattern = .*\S.*
```

## 4. Service, delivery preferences and participants

### `serviceInfo`

Declaration: element; XSD line 1106.

```text
SEQUENCE [Mandatory]
  requestType [Optional] : type_requestType
  requestSubType [Optional, repeatable] : type_requestSubType
  requestingAgencyPreviousRequestId [Optional] : xs:string
  serviceType [Mandatory] : type_serviceType
  serviceLevel [Optional] : ref
  itemFormat [Optional] : ref
  needBeforeDate [Optional] : type_utcDateTime
  supplierReviewInterval [Optional] : type_positiveDayTimeDuration
  lateResponseHandling [Optional] : type_lateResponseHandling
  copyrightCompliance [Optional] : type_schemeValuePair
  anyEdition [Optional] : type_yesNo
  preferredEdition [Optional] : type_preferredEdition
  startDate [Optional] : type_utcDateTime
  endDate [Optional] : type_utcDateTime
  note [Optional] : xs:string
  extensions [Optional] : type_extensions
```

### `serviceLevel`

Declaration: element; XSD line 1129.

```text
serviceLevel : type_schemeValuePair
```

### `supplierInfo`

Declaration: element; XSD line 1290.

```text
SEQUENCE [Mandatory]
  sortOrder [Optional] : ref
  supplierCode [Optional] : type_agencyId
  supplierNetworkId [Optional] : type_agencyId
  alternateAgencyId [Optional, repeatable] : type_agencyId
  supplierDescription [Optional] : xs:string
  address [Optional, repeatable] : ref
  email [Optional] : type_nonBlankValue
  requestReference [Optional, repeatable] : ref
  bibliographicRecordId [Optional] : ref
  callNumber [Optional] : xs:string
  summaryHoldings [Optional] : xs:string
  availabilityNote [Optional] : xs:string
  extensions [Optional] : type_extensions
```

### `sortOrder`

Declaration: element; XSD line 1182.

```text
RESTRICTION : xs:integer
  minInclusive = 0
```

### `requestedDeliveryInfo`

Declaration: element; XSD line 1000.

Ranked delivery alternatives; repeated at request level. Optional label(s) and the shared physical address with destination contact details and scoped libraryCode.

```text
SEQUENCE [Mandatory]
  sortOrder [Optional] : ref
  address [Optional] : ref
  deliveryMethod [Optional] : ref
  courierName [Optional] : ref
  shippingLabel [Optional, repeatable] : ref
  extensions [Optional] : type_extensions
```

### `requestingAgencyInfo`

Declaration: element; XSD line 1039.

```text
SEQUENCE [Mandatory]
  requestingAgencyCode [Mandatory] : type_agencyId
  requestingNetworkId [Optional] : type_agencyId
  alternateAgencyId [Optional, repeatable] : type_agencyId
  name [Optional] : xs:string
  contactName [Optional] : xs:string
  address [Optional, repeatable] : ref
  email [Optional] : type_nonBlankValue
  extensions [Optional] : type_extensions
```

### `patronInfo`

Declaration: element; XSD line 954.

Patron information is optional at request level; disclose only as authorized and necessary.

```text
SEQUENCE [Mandatory]
  patronId [Optional] : xs:string
  surname [Optional] : xs:string
  givenName [Optional] : xs:string
  patronType [Optional] : type_schemeValuePair
  sendToPatron [Optional] : type_yesNo
  address [Optional, repeatable] : ref
  extensions [Optional] : type_extensions
```

### `address`

Declaration: element; XSD line 708.

```text
SEQUENCE [Mandatory]
  CHOICE [Mandatory]
    electronicAddress [Mandatory] : ref
    physicalAddress [Mandatory] : ref
```

### `physicalAddress`

Declaration: element; XSD line 985.

```text
physicalAddress : type_physicalAddress
```

### `type_physicalAddress`

Declaration: complexType; XSD line 970.

Shared physical address with optional destination name, contactName, phone and scoped libraryCode. Established transaction-specific delivery addresses take precedence over directory defaults. Pickup location coincides only where the actual delivery destination is the pickup point.

```text
SEQUENCE [Mandatory]
  line1 [Optional] : xs:string
  line2 [Optional] : xs:string
  locality [Optional] : xs:string
  postalCode [Optional] : xs:string
  region [Optional] : xs:string
  country [Optional] : type_schemeValuePair
  name [Optional] : xs:string
  contactName [Optional] : xs:string
  phone [Optional] : xs:string
  libraryCode [Optional] : type_schemeValuePair
```

### `electronicAddress`

Declaration: element; XSD line 857.

```text
SEQUENCE [Mandatory]
  electronicAddressType [Mandatory] : type_schemeValuePair
  electronicAddressData [Mandatory] : xs:string
```

### `deliveryMethod`

Declaration: element; XSD line 853.

```text
deliveryMethod : type_schemeValuePair
```

### `courierName`

Declaration: element; XSD line 799.

```text
courierName : type_schemeValuePair
```

### `itemFormat`

Declaration: element; XSD line 907.

```text
itemFormat : type_schemeValuePair
```

### `loanCondition`

Declaration: element; XSD line 909.

```text
loanCondition : type_schemeValuePair
```

## 5. Fulfillment, messaging and errors

### `action`

Declaration: element; XSD line 706.

```text
action : type_action
```

### `messageInfo`

Declaration: element; XSD line 939.

```text
SEQUENCE [Mandatory]
  reasonForMessage [Mandatory] : type_reasonForMessage
  answerYesNo [Optional] : type_yesNo
  note [Optional] : xs:string
  reasonUnfilled [Optional] : type_schemeValuePair
  reasonRetry [Optional] : type_schemeValuePair
  extensions [Optional] : type_extensions
```

### `statusInfo`

Declaration: element; XSD line 1190.

Optional on the Supplying Agency Message, but status and lastChange are mandatory within it; application-level status-reporting requirements still apply. Omission asserts no status and does not clear prior status, lastChange or dates. See statusInfo.md. Revised due dates require statusInfo; expiry or credential replacement alone does not imply a new status. See ebookLending.md.

```text
SEQUENCE [Mandatory]
  status [Mandatory] : type_status
  expectedDeliveryDate [Optional] : type_utcDateTime
  dueDate [Optional] : type_utcDateTime
  lastChange [Mandatory] : type_utcDateTime
  extensions [Optional] : type_extensions
```

### `retryInfo`

Declaration: element; XSD line 1083.

```text
SEQUENCE [Mandatory]
  edition [Optional, repeatable] : ref
  itemFormat [Optional, repeatable] : ref
  volume [Optional, repeatable] : ref
  serviceType [Optional] : type_serviceType
  serviceLevel [Optional, repeatable] : ref
  deliveryMethod [Optional, repeatable] : ref
  courierName [Optional, repeatable] : ref
  paymentMethod [Optional, repeatable] : ref
  publicationType [Optional] : type_schemeValuePair
  bibliographicInfo [Optional] : ref
  dueDate [Optional] : type_utcDateTime
  requestedDeliveryInfo [Optional] : ref
  availableItems [Optional] : ref
  retryBefore [Optional] : type_utcDateTime
  retryAfter [Optional] : type_utcDateTime
  extensions [Optional] : type_extensions
```

### `errorData`

Declaration: element; XSD line 870.

```text
SEQUENCE [Mandatory]
  severity [Mandatory] : type_errorSeverity
  errorType [Mandatory] : type_errorType
  errorCode [Mandatory] : type_errorCode
  supplyingAgencyId [Optional] : ref
  supplyingNetworkId [Optional] : type_agencyId
  errorPath [Optional] : type_qPath
  errorValue [Optional] : xs:string
  helpText [Mandatory] : type_nonBlankValue
  profileRef [Optional] : type_diagnosticProfileRef
  extensions [Optional] : type_extensions
```

## 6. Delivery, electronic access, physical items, shipment, return, loss and replacement

### `deliveryInfo`

Declaration: element; XSD line 801.

Date of dispatch and either flat itemId list or structured itemInfo, followed by other delivery information. Dispatch report is an event, not an enumeration of all historical dispatches. Electronic fulfillment may use URL and optional accessInfo; correction alone does not restart a loan.

```text
SEQUENCE [Mandatory]
  dateSent [Mandatory] : type_utcDateTime
  CHOICE [Optional]
    itemId [Mandatory, repeatable] : xs:string
    itemInfo [Mandatory, repeatable] : type_deliveredItem
  URL [Optional] : xs:string
  accessInfo [Optional] : ref
  deliveryMethod [Optional] : ref
  address [Optional] : ref
  sentToPatron [Optional] : type_yesNo
  itemFormat [Optional] : ref
  serviceType [Optional] : type_serviceType
  paymentMethod [Optional] : ref
  extensions [Optional] : type_extensions
```

### `accessInfo`

Declaration: element; XSD line 824.

Optional nonempty electronic-delivery group with an opaque requester patronId and/or a loan/resource-scoped accessCredential and/or lifetime printingLimit (pages) and copyingLimit (clipboard characters). -1 denotes unlimited, 0 denotes prohibited, positive integers denote the maximum, omission asserts no value. Protect credentials from unauthorized disclosure and never use this element for institutional account credentials. See ebookLending.md.

```text
CHOICE [Mandatory]
  SEQUENCE [Mandatory]
    patronId [Mandatory] : type_nonBlankValue
    accessCredential [Optional] : type_nonBlankValue
    printingLimit [Optional] : type_usageLimit
    copyingLimit [Optional] : type_usageLimit
  SEQUENCE [Mandatory]
    accessCredential [Mandatory] : type_nonBlankValue
    printingLimit [Optional] : type_usageLimit
    copyingLimit [Optional] : type_usageLimit
  SEQUENCE [Mandatory]
    printingLimit [Mandatory] : type_usageLimit
    copyingLimit [Optional] : type_usageLimit
  copyingLimit [Mandatory] : type_usageLimit
```

### `shippingInfo`

Declaration: element; XSD line 1161.

Alternative flat courier/tracking or structured packageInfo; those forms cannot coexist in one occurrence. Existing insurance fields remain transaction/shipment context fields in the schema. Repeatable insuranceInfo associates actual coverage with a physical item and shipment, not a financial assessment.

```text
SEQUENCE [Mandatory]
  CHOICE [Optional]
    SEQUENCE [Mandatory]
      courierName [Mandatory] : ref
      trackingId [Optional, repeatable] : xs:string
    trackingId [Mandatory, repeatable] : xs:string
    packageInfo [Mandatory, repeatable] : type_packageInfo
  insurance [Optional] : type_yesNo
  insuranceThirdParty [Optional] : type_yesNo
  thirdPartyName [Optional] : xs:string
  insuranceCosts [Optional, repeatable] : type_costs
  insuranceInfo [Optional, repeatable] : ref
  extensions [Optional] : type_extensions
```

### `shippingLabel`

Declaration: element; XSD line 1146.

Repeatable prepaid label URL with optional courier and tracking identifier. Label generation is not dispatch; context determines outbound or return direction.

```text
shippingLabel : type_shippingLabel
```

### `type_shippingLabel`

Declaration: complexType; XSD line 1138.

```text
SEQUENCE [Mandatory]
  URL [Mandatory] : type_nonBlankURI
  courierName [Optional] : ref
  trackingId [Optional] : type_nonBlankValue
```

### `type_insuranceInfo`

Declaration: complexType; XSD line 1149.

```text
SEQUENCE [Mandatory]
  itemId [Mandatory] : type_nonBlankValue
  insuranceCarrier [Optional] : type_nonBlankValue
  insuredValue [Optional] : type_costs
  policyNumber [Optional] : type_nonBlankValue
  trackingId [Optional] : type_nonBlankValue
```

### `insuranceInfo`

Declaration: element; XSD line 1159.

Item-level actual insurance coverage using supplier-assigned itemId, insurer, coverage value, policy and tracking. Charge assessment uses financialInfo.

```text
insuranceInfo : type_insuranceInfo
```

### `returnInfo`

Declaration: element; XSD line 1072.

Identifies a supplier-designated return destination; no change in the responsible party is implied by a different address.

```text
SEQUENCE [Mandatory]
  returnAgencyId [Optional] : type_agencyId
  name [Optional] : xs:string
  physicalAddress [Optional] : ref
  shippingLabel [Optional, repeatable] : ref
```

### `itemRefs`

Declaration: element; XSD line 546.

References original supplier-assigned itemIds for requester events and supplier incident/recovery events; does not imply return receipt or identify a replacement object.

```text
itemRefs : type_itemReferences
```

### `returnedItems`

Declaration: element; XSD line 547.

References previously loaned items received back by the supplier; event delta rather than cumulative list.

```text
returnedItems : type_itemReferences
```

### `type_deliveredItem`

Declaration: complexType; XSD line 681.

One stable supplier-assigned itemId identifies a physical object, with one or more agreed bibliographic units. An identifier need not be a barcode; a temporary transaction-specific identifier is allowed. The mapped units need not enumerate incidental bound contents.

```text
SEQUENCE [Mandatory]
  itemId [Mandatory] : type_nonBlankValue
  bibliographicUnit [Mandatory, repeatable] : type_bibliographicUnit
```

### `type_itemReferences`

Declaration: complexType; XSD line 690.

```text
SEQUENCE [Mandatory]
  itemId [Mandatory, repeatable] : type_nonBlankValue
```

### `type_packageInfo`

Declaration: complexType; XSD line 698.

Identifies a package by its reported courier/tracking information and its transaction-specific item references; shared tracking identifiers across transactions are permitted.

```text
SEQUENCE [Mandatory]
  courierName [Optional] : ref
  trackingId [Optional, repeatable] : type_nonBlankValue
  itemId [Mandatory, repeatable] : type_nonBlankValue
```

### `lostInfo`

Declaration: element; XSD line 552.

Optional original-material loss details; reason is an open code. Substantive content and affected-item correlation are application checks.

```text
SEQUENCE [Mandatory]
  itemRefs [Optional] : ref
  lostDate [Optional] : xs:date
  lostReason [Optional] : type_schemeValuePair
  note [Optional] : xs:string
  extensions [Optional] : type_extensions
```

### `damagedInfo`

Declaration: element; XSD line 564.

Optional original-material damage details; damage type is an open code. Does not discharge the return obligation.

```text
SEQUENCE [Mandatory]
  itemRefs [Optional] : ref
  damageDate [Optional] : xs:date
  damageType [Optional] : type_schemeValuePair
  note [Optional] : xs:string
  extensions [Optional] : type_extensions
```

### `replacementInfo`

Declaration: element; XSD line 579.

Repeatable on both agency messages; identifies a replacement arrangement within the original transaction, not a new loan or accounting record.

```text
replacementInfo : type_replacementInfo
```

### `type_replacementInfo`

Declaration: complexType; XSD line 581.

Replacement status and identifier are required. Affected original items are distinct from the replacement material; replacement scope may be an entire set. Actor, transition and charge-reference semantics are application checks.

```text
SEQUENCE [Mandatory]
  replacementId [Mandatory] : type_nonBlankValue
  replacementStatus [Mandatory] : type_replacementStatus
  itemRefs [Optional] : ref
  appliesToLineItemId [Optional, repeatable] : type_financialIdentifier
  bibliographicItemId [Optional, repeatable] : ref
  replacementItemUrl [Optional] : xs:anyURI
  replacementDueDate [Optional] : xs:date
  replacementDeliveryAddress [Optional] : anonymous type
    SEQUENCE [Mandatory]
      physicalAddress [Mandatory] : ref
  purchaseDate [Optional] : xs:date
  purchaseReference [Optional] : type_nonBlankValue
  shippingInfo [Optional] : type_replacementShippingInfo
  note [Optional] : xs:string
  extensions [Optional] : type_extensions
```

### `type_replacementShippingInfo`

Declaration: complexType; XSD line 607.

Flat courier/tracking only, scoped to the replacement shipment. No package membership referencing original loan items.

```text
SEQUENCE [Mandatory]
  CHOICE [Mandatory]
    SEQUENCE [Mandatory]
      courierName [Mandatory] : ref
      trackingId [Optional, repeatable] : type_nonBlankValue
    trackingId [Mandatory, repeatable] : type_nonBlankValue
  extensions [Optional] : type_extensions
```

## 7. Conditional negotiation

### `conditionInfo`

Declaration: element; XSD line 347.

At least one substantive term is structurally required: availableItems, lendingConditions, financialConditions, prepaymentRequired or extensions. Each alternative permits the remaining terms shown in order. Acceptance decisions reference the proposal separately.

```text
SEQUENCE [Mandatory]
  conditionSetId [Mandatory] : ref
  previousConditionSetId [Optional] : type_conditionSetId
  proposalExpiresAt [Mandatory] : ref
  CHOICE [Mandatory]
    SEQUENCE [Mandatory]
      serviceType [Mandatory] : type_serviceType
      serviceLevel [Optional] : ref
      publicationType [Optional] : type_schemeValuePair
      itemFormat [Optional] : ref
      bibliographicInfo [Optional] : ref
      dueDate [Optional] : type_utcDateTime
      deliveryMethod [Optional] : ref
      courierName [Optional] : ref
      paymentMethod [Optional] : ref
      requestedDeliveryInfo [Optional] : ref
      availableItems [Optional] : ref
      lendingConditions [Optional] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      serviceLevel [Mandatory] : ref
      publicationType [Optional] : type_schemeValuePair
      itemFormat [Optional] : ref
      bibliographicInfo [Optional] : ref
      dueDate [Optional] : type_utcDateTime
      deliveryMethod [Optional] : ref
      courierName [Optional] : ref
      paymentMethod [Optional] : ref
      requestedDeliveryInfo [Optional] : ref
      availableItems [Optional] : ref
      lendingConditions [Optional] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      publicationType [Mandatory] : type_schemeValuePair
      itemFormat [Optional] : ref
      bibliographicInfo [Optional] : ref
      dueDate [Optional] : type_utcDateTime
      deliveryMethod [Optional] : ref
      courierName [Optional] : ref
      paymentMethod [Optional] : ref
      requestedDeliveryInfo [Optional] : ref
      availableItems [Optional] : ref
      lendingConditions [Optional] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      itemFormat [Mandatory] : ref
      bibliographicInfo [Optional] : ref
      dueDate [Optional] : type_utcDateTime
      deliveryMethod [Optional] : ref
      courierName [Optional] : ref
      paymentMethod [Optional] : ref
      requestedDeliveryInfo [Optional] : ref
      availableItems [Optional] : ref
      lendingConditions [Optional] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      bibliographicInfo [Mandatory] : ref
      dueDate [Optional] : type_utcDateTime
      deliveryMethod [Optional] : ref
      courierName [Optional] : ref
      paymentMethod [Optional] : ref
      requestedDeliveryInfo [Optional] : ref
      availableItems [Optional] : ref
      lendingConditions [Optional] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      dueDate [Mandatory] : type_utcDateTime
      deliveryMethod [Optional] : ref
      courierName [Optional] : ref
      paymentMethod [Optional] : ref
      requestedDeliveryInfo [Optional] : ref
      availableItems [Optional] : ref
      lendingConditions [Optional] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      deliveryMethod [Mandatory] : ref
      courierName [Optional] : ref
      paymentMethod [Optional] : ref
      requestedDeliveryInfo [Optional] : ref
      availableItems [Optional] : ref
      lendingConditions [Optional] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      courierName [Mandatory] : ref
      paymentMethod [Optional] : ref
      requestedDeliveryInfo [Optional] : ref
      availableItems [Optional] : ref
      lendingConditions [Optional] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      paymentMethod [Mandatory] : ref
      requestedDeliveryInfo [Optional] : ref
      availableItems [Optional] : ref
      lendingConditions [Optional] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      requestedDeliveryInfo [Mandatory] : ref
      availableItems [Optional] : ref
      lendingConditions [Optional] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      availableItems [Mandatory] : ref
      lendingConditions [Optional] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      lendingConditions [Mandatory] : ref
      financialConditions [Optional] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      financialConditions [Mandatory] : ref
      prepaymentRequired [Optional] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      prepaymentRequired [Mandatory] : type_yesNo
      extensions [Optional] : type_extensions
    SEQUENCE [Mandatory]
      extensions [Mandatory] : type_extensions
```

### `lendingConditions`

Declaration: element; XSD line 509.

```text
SEQUENCE [Mandatory]
  loanCondition [Mandatory, repeatable] : ref
```

### `financialConditions`

Declaration: element; XSD line 517.

```text
SEQUENCE [Mandatory]
  financialCondition [Mandatory, repeatable] : type_financialCondition
```

### `availableItems`

Declaration: element; XSD line 538.

Complete proposed fulfillment scope, not a list of unavailable units or incremental changes. It may be the sole substantive negotiation term.

```text
SEQUENCE [Mandatory]
  availableItem [Mandatory, repeatable] : type_bibliographicUnit
```

### `conditionSetId`

Declaration: element; XSD line 525.

```text
conditionSetId : type_conditionSetId
```

### `type_conditionSetId`

Declaration: simpleType; XSD line 1385.

```text
RESTRICTION : xs:string
  pattern = .*\S.*
```

### `type_financialCondition`

Declaration: complexType; XSD line 1473.

```text
SEQUENCE [Mandatory]
  costType [Mandatory] : type_schemeValuePair
  amount [Mandatory] : type_costs
```

## 8. Financial information

### `billingInfo`

Declaration: element; XSD line 769.

```text
SEQUENCE [Mandatory]
  paymentMethod [Optional] : ref
  maximumCosts [Optional] : type_costs
  billingMethod [Optional] : type_schemeValuePair
  billingName [Optional] : xs:string
  address [Optional] : ref
  extensions [Optional] : type_extensions
```

### `paymentMethod`

Declaration: element; XSD line 968.

```text
paymentMethod : type_schemeValuePair
```

### `financialInfo`

Declaration: element; XSD line 326.

Independent incremental financial information. Currency, substantive event content, applicable identifiers, authorization, corrections and settlement require application validation. Completion of fulfillment does not imply settlement.

```text
SEQUENCE [Mandatory]
  financialResponsibility [Optional] : type_agencyId
  billingMethod [Optional] : type_schemeValuePair
  requestingAgencyFinancialTransactionId [Optional] : type_financialIdentifier
  supplyingAgencyFinancialTransactionId [Optional] : type_financialIdentifier
  currencyCode [Optional] : type_schemeValuePair
  lineItems [Optional] : type_financialLineItems
  adjustments [Optional] : type_financialAdjustments
  totalAmount [Optional] : type_financialAmount
  financialStatus [Optional] : type_financialStatus
  invoiceInfo [Optional, repeatable] : type_invoiceInfo
  paymentInfo [Optional, repeatable] : type_paymentInfo
  extensions [Optional] : type_extensions
```

### `type_costs`

Declaration: complexType; XSD line 1480.

```text
SEQUENCE [Mandatory]
  currencyCode [Mandatory] : type_schemeValuePair
  monetaryValue [Mandatory] : xs:decimal
```

### `type_financialIdentifier`

Declaration: simpleType; XSD line 1392.

```text
RESTRICTION : xs:string
  pattern = .*\S.*
```

### `type_financialAmount`

Declaration: simpleType; XSD line 1400.

```text
RESTRICTION : xs:decimal
  minInclusive = 0
```

### `type_financialLineItems`

Declaration: complexType; XSD line 1406.

```text
SEQUENCE [Mandatory]
  lineItem [Mandatory, repeatable] : type_financialLineItem
```

### `type_financialLineItem`

Declaration: complexType; XSD line 1414.

A first assessment requires cost type and amount even though a status-only update can omit them in the XSD.

```text
SEQUENCE [Mandatory]
  lineItemId [Mandatory] : type_financialIdentifier
  costType [Optional] : type_schemeValuePair
  monetaryValue [Optional] : type_financialAmount
  chargeStatus [Optional] : type_financialObligationStatus
  extensions [Optional] : type_extensions
```

### `type_financialAdjustments`

Declaration: complexType; XSD line 1424.

```text
SEQUENCE [Mandatory]
  adjustment [Mandatory, repeatable] : type_financialAdjustment
```

### `type_financialAdjustment`

Declaration: complexType; XSD line 1430.

Targets a line item or invoice and communicates a revised amount, not an unqualified signed delta.

```text
SEQUENCE [Mandatory]
  adjustmentId [Mandatory] : type_financialIdentifier
  CHOICE [Mandatory]
    appliesToLineItemId [Mandatory] : type_financialIdentifier
    appliesToInvoiceId [Mandatory] : type_financialIdentifier
  revisedAmount [Mandatory] : type_financialAmount
  adjustmentReason [Optional] : xs:string
  extensions [Optional] : type_extensions
```

### `type_invoiceInfo`

Declaration: complexType; XSD line 1445.

Invoice identity and allocated amounts attributable to the current transaction; invoice can span transactions.

```text
SEQUENCE [Mandatory]
  invoiceId [Mandatory] : type_financialIdentifier
  invoiceDate [Optional] : xs:date
  invoiceDueDate [Optional] : xs:date
  invoiceAmount [Optional] : type_financialAmount
  appliesToLineItemId [Optional, repeatable] : type_financialIdentifier
  invoiceStatus [Optional] : type_financialObligationStatus
  extensions [Optional] : type_extensions
```

### `type_paymentInfo`

Declaration: complexType; XSD line 1457.

Payment reference and scoped details; a requester report does not itself establish supplier-confirmed settlement.

```text
SEQUENCE [Mandatory]
  paymentReference [Mandatory] : type_financialIdentifier
  paymentMethod [Optional] : ref
  paymentStatus [Optional] : type_paymentStatus
  paymentDate [Optional] : xs:date
  paymentAmount [Optional] : type_financialAmount
  appliesToInvoiceId [Optional, repeatable] : type_financialIdentifier
  appliesToLineItemId [Optional, repeatable] : type_financialIdentifier
  proofOfPayment [Optional] : type_financialIdentifier
  extensions [Optional] : type_extensions
```

## 9. Extension and open-code mechanisms

### `type_extensions`

Declaration: complexType; XSD line 1358.

```text
SEQUENCE [Mandatory]
  extension [Mandatory, repeatable] : type_extension
```

### `type_extension`

Declaration: complexType; XSD line 1367.

Exactly one namespace-qualified foreign payload, with declared processing level and version. Core schema validation skips payload details.

```text
SEQUENCE [Mandatory]
  processingLevel [Mandatory] : type_extensionProcessingLevel
  extensionVersion [Mandatory] : type_extensionVersion
  ANY [Mandatory] : namespace=##other; processContents=skip
```

### `type_schemeValuePair`

Declaration: complexType; XSD line 1487.

An open-code string with optional namespace-qualified scheme URI. Open-code list semantics must be validated against the applicable scheme.

```text
SIMPLE CONTENT
  EXTENSION : xs:string
    @scheme [optional] : xs:anyURI (namespace-qualified)
```

## 10. Broker, event correlation, human communication and undo

### `bibliographicMatchInfo`

Declaration: element; XSD line 1204.

```text
SEQUENCE [Mandatory]
  matchingAlgorithm [Mandatory] : type_nonBlankValue
  matchKey [Optional] : type_nonBlankValue
```

### `requestReference`

Declaration: element; XSD line 1213.

```text
SEQUENCE [Mandatory]
  agencyId [Mandatory] : type_agencyId
  requestId [Mandatory] : type_nonBlankValue
  requestIdRole [Optional] : type_requestIdRole
```

### `scope`

Declaration: element; XSD line 1223.

```text
SEQUENCE [Mandatory]
  scopeType [Mandatory] : type_scopeType
  agencyId [Mandatory] : type_agencyId
  requestReference [Optional] : ref
```

### `supplierReviewInfo`

Declaration: element; XSD line 1233.

```text
SEQUENCE [Mandatory]
  reviewStatus [Mandatory] : type_reviewStatus
  reviewReason [Optional] : type_schemeValuePair
```

### `reportedStatusInfo`

Declaration: element; XSD line 1242.

```text
SEQUENCE [Mandatory]
  requestReference [Mandatory] : ref
  statusInfo [Mandatory] : ref
```

### `messageId`

Declaration: element; XSD line 1331.

```text
messageId : type_nonBlankValue
```

### `inReplyTo`

Declaration: element; XSD line 1332.

```text
inReplyTo : type_nonBlankValue
```

### `group_messageCorrelation`

Declaration: group; XSD line 1333.

```text
SEQUENCE [Mandatory]
  messageId [Mandatory] : ref
  inReplyTo [Optional] : ref
```

### `humanCommunication`

Declaration: element; XSD line 929.

```text
humanCommunication : type_humanCommunication
```

### `type_humanCommunication`

Declaration: complexType; XSD line 931.

```text
SEQUENCE [Mandatory]
  subject [Optional] : xs:string
  message [Mandatory] : xs:string
  language [Optional] : xs:language
```

### `undoInfo`

Declaration: element; XSD line 918.

```text
undoInfo : type_undoInfo
```

### `type_undoInfo`

Declaration: complexType; XSD line 919.

```text
SEQUENCE [Mandatory]
  proposalExpiresAt [Mandatory] : ref
  proposedStatus [Optional] : type_status
```

### `type_diagnosticProfileRef`

Declaration: complexType; XSD line 887.

```text
SEQUENCE [Mandatory]
  profileId [Mandatory] : type_nonBlankValue
  profileVersion [Mandatory] : type_nonBlankValue
```

### `type_errorCode`

Declaration: complexType; XSD line 894.

```text
SIMPLE CONTENT
  EXTENSION : type_nonBlankValue
    @scheme [optional] : xs:anyURI (namespace-qualified)
```

## 11. Implementer profiles and capabilities

### `type_profileUnavailable`

Declaration: complexType; XSD line 1763.

```text
SEQUENCE [Mandatory]
  note [Optional] : xs:string
```

### `type_implementerProfile`

Declaration: complexType; XSD line 1769.

```text
SEQUENCE [Mandatory]
  profileInfo [Mandatory] : type_profileInfo
  agencyInfo [Mandatory] : type_agencyInfo
  implementationInfo [Mandatory] : type_implementationInfo
  authenticationInfo [Mandatory] : type_authenticationInfo
  communityProfile [Optional, repeatable] : type_communityProfile
  borrowingCapabilities [Optional] : type_profileWorkflows
  lendingCapabilities [Optional] : type_profileWorkflows
  transferCapabilities [Optional] : type_transferCapabilities
  bibliographicCapabilities [Optional] : type_bibliographicCapabilities
  deliveryCapabilities [Optional] : type_deliveryCapabilities
  ebookCapabilities [Optional, repeatable] : type_ebookCapabilities
  shippingCapabilities [Optional, repeatable] : type_shippingCapabilities
  financialCapabilities [Optional, repeatable] : type_financialCapabilities
  patronCapabilities [Optional, repeatable] : type_patronCapabilities
  dataRetentionSchedule [Optional, repeatable] : type_dataRetentionSchedule
  requestRequirements [Optional, repeatable] : type_requestRequirements
  conversionCapabilities [Optional] : type_conversionCapabilities
  undoCapabilities [Optional, repeatable] : type_undoCapabilities
  brokerCapabilities [Optional] : type_brokerCapabilities
  openCodesSupported [Optional] : type_openCodesSupported
  extensionsSupported [Optional, repeatable] : type_extensionsSupported
  deflectionPolicies [Optional] : type_deflectionPolicies
  extensions [Optional] : type_extensions
```

### `type_profileInfo`

Declaration: complexType; XSD line 1797.

```text
SEQUENCE [Mandatory]
  profileId [Mandatory] : type_nonBlankValue
  profileVersion [Mandatory] : type_nonBlankValue
  lastUpdated [Mandatory] : xs:date
  ttl [Optional] : type_positiveDayTimeDuration
  messageReplayRetentionPeriod [Optional] : type_positiveDayTimeDuration
```

### `type_agencyInfo`

Declaration: complexType; XSD line 1807.

```text
SEQUENCE [Mandatory]
  agencyId [Mandatory] : type_agencyId
  networkId [Optional] : type_agencyId
  alternateAgencyId [Optional, repeatable] : type_agencyId
  name [Mandatory] : type_nonBlankValue
  email [Optional] : type_nonBlankValue
  physicalAddress [Optional, repeatable] : type_physicalAddress
```

### `type_implementationInfo`

Declaration: complexType; XSD line 1818.

```text
SEQUENCE [Mandatory]
  softwareName [Mandatory] : type_nonBlankValue
  vendor [Optional] : type_nonBlankValue
  softwareVersion [Optional] : type_nonBlankValue
  protocolVersion [Mandatory, repeatable] : type_nonBlankValue
  endpoint [Mandatory, repeatable] : xs:anyURI
```

### `type_communityProfile`

Declaration: complexType; XSD line 1828.

```text
SEQUENCE [Mandatory]
  profileURI [Mandatory] : xs:anyURI
  profileVersion [Optional] : type_nonBlankValue
```

### `type_authenticationInfo`

Declaration: complexType; XSD line 1843.

```text
SEQUENCE [Mandatory]
  sendingModel [Mandatory, repeatable] : type_profileAuthenticationModel
  receivingModel [Mandatory, repeatable] : type_profileAuthenticationModel
  oauthInfo [Optional] : type_oauthInfo
  pkiInfo [Optional] : type_pkiInfo
  federationInfo [Optional] : type_federationInfo
  note [Optional] : xs:string
```

### `type_oauthInfo`

Declaration: complexType; XSD line 1854.

```text
SEQUENCE [Mandatory]
  grantType [Mandatory, repeatable] : type_schemeValuePair
  clientAuthenticationMethod [Mandatory, repeatable] : type_schemeValuePair
  tokenType [Optional] : type_schemeValuePair
  issuerMetadataURL [Optional] : xs:anyURI
  resourceMetadataURL [Optional] : xs:anyURI
  audience [Optional, repeatable] : type_nonBlankValue
  expectedTokenLifetime [Optional] : type_positiveDayTimeDuration
```

### `type_pkiInfo`

Declaration: complexType; XSD line 1866.

```text
SEQUENCE [Mandatory]
  trustArrangement [Mandatory, repeatable] : type_schemeValuePair
  credentialFormat [Mandatory, repeatable] : type_schemeValuePair
  signatureAlgorithm [Mandatory, repeatable] : type_schemeValuePair
  credentialAuthority [Optional, repeatable] : type_credentialAuthority
  securityContact [Optional] : type_nonBlankValue
```

### `type_credentialAuthority`

Declaration: complexType; XSD line 1884.

```text
SEQUENCE [Mandatory]
  scope [Mandatory] : type_credentialAuthorityScope
  authorityId [Mandatory] : type_agencyId
  keySetURI [Optional] : xs:anyURI
  certificateURI [Optional, repeatable] : xs:anyURI
  keyId [Optional, repeatable] : type_nonBlankValue
```

### `type_federationInfo`

Declaration: complexType; XSD line 1894.

```text
SEQUENCE [Mandatory]
  trustAnchor [Optional, repeatable] : xs:anyURI
  entityConfigurationURI [Optional] : xs:anyURI
  note [Optional] : xs:string
  extensions [Optional] : type_extensions
```

### `type_profileCapability`

Declaration: complexType; XSD line 1910.

```text
SIMPLE CONTENT
  EXTENSION : type_profileCapabilityValue
    @deliveryChannelRef [optional] : type_nonBlankValue (namespace-qualified)
```

### `type_profileWorkflows`

Declaration: complexType; XSD line 1928.

```text
CHOICE [Mandatory]
  SEQUENCE [Mandatory]
    copy [Mandatory] : type_profileCopyWorkflow
    loan [Optional] : type_profileLoanWorkflow
  loan [Mandatory] : type_profileLoanWorkflow
```

### `type_profileCopyWorkflow`

Declaration: complexType; XSD line 1938.

```text
SEQUENCE [Mandatory]
  CHOICE [Optional, repeatable]
    copyOrLoan [Mandatory] : type_profileCapability
    cancellation [Mandatory] : type_profileCapability
    expectToSupply [Mandatory] : type_profileCapability
    willSupply [Mandatory] : type_profileCapability
    received [Mandatory] : type_profileCapability
    conditionalNegotiation [Mandatory] : type_profileCapability
    counterProposal [Mandatory] : type_profileCapability
    financialReconciliation [Mandatory] : type_profileCapability
    humanCommunication [Mandatory] : type_profileCapability
    undo [Mandatory] : type_profileCapability
    correctedDelivery [Mandatory] : type_profileCapability
  serviceLevelSupported [Mandatory, repeatable] : type_schemeValuePair
  copyrightComplianceSupported [Optional, repeatable] : type_schemeValuePair
```

### `type_profileLoanWorkflow`

Declaration: complexType; XSD line 1958.

```text
SEQUENCE [Mandatory]
  CHOICE [Optional, repeatable]
    copyOrLoan [Mandatory] : type_profileCapability
    cancellation [Mandatory] : type_profileCapability
    expectToSupply [Mandatory] : type_profileCapability
    willSupply [Mandatory] : type_profileCapability
    received [Mandatory] : type_profileCapability
    conditionalNegotiation [Mandatory] : type_profileCapability
    counterProposal [Mandatory] : type_profileCapability
    financialReconciliation [Mandatory] : type_profileCapability
    humanCommunication [Mandatory] : type_profileCapability
    undo [Mandatory] : type_profileCapability
    renewal [Mandatory] : type_profileCapability
    recall [Mandatory] : type_profileCapability
    holdReturn [Mandatory] : type_profileCapability
    shippedForward [Mandatory] : type_profileCapability
    shippedReturn [Mandatory] : type_profileCapability
    multiVolume [Mandatory] : type_profileCapability
    partialFulfillment [Mandatory] : type_profileCapability
    partialReturn [Mandatory] : type_profileCapability
    lost [Mandatory] : type_profileCapability
    declaredLost [Mandatory] : type_profileCapability
    damaged [Mandatory] : type_profileCapability
    found [Mandatory] : type_profileCapability
    claimReturned [Mandatory] : type_profileCapability
    replacementManagement [Mandatory] : type_profileCapability
  serviceLevelSupported [Mandatory, repeatable] : type_schemeValuePair
```

### `type_transferCapabilities`

Declaration: complexType; XSD line 2005.

```text
CHOICE [Mandatory]
  SEQUENCE [Mandatory]
    outgoingTransfer [Mandatory] : type_profileOutgoingTransfer
    incomingTransfer [Optional] : type_profileIncomingTransfer
  incomingTransfer [Mandatory] : type_profileIncomingTransfer
```

### `type_profileOutgoingTransfer`

Declaration: complexType; XSD line 2015.

```text
SEQUENCE [Mandatory]
  serviceTypeSupported [Mandatory, repeatable] : type_profileServiceType
  originatingActionSupported [Optional, repeatable] : type_profileOriginatingAction
```

### `type_profileIncomingTransfer`

Declaration: complexType; XSD line 2022.

```text
SEQUENCE [Mandatory]
  serviceTypeSupported [Mandatory, repeatable] : type_profileServiceType
  originatingActionSupported [Optional, repeatable] : type_profileOriginatingAction
  requirement [Optional, repeatable] : type_profileRequirement
  automationRequirements [Optional] : type_automationRequirements
```

### `type_bibliographicCapabilities`

Declaration: complexType; XSD line 2031.

```text
SEQUENCE [Mandatory]
  workflowRef [Mandatory, repeatable] : type_profileWorkflowRef
  bibliographicRecordIdentifierCode [Optional, repeatable] : type_schemeValuePair
  bibliographicItemIdentifierCode [Optional, repeatable] : type_schemeValuePair
  localBibliographicIdentifiers [Optional] : type_profileCapabilityValue
  bibliographicMetadataMatching [Optional] : type_profileCapabilityValue
  bibliographicMatchInfo [Optional, repeatable] : type_profileBibliographicMatchInfo
  linkedDataIdentifierSupported [Optional, repeatable] : type_schemeValuePair
```

### `type_profileBibliographicMatchInfo`

Declaration: complexType; XSD line 2043.

```text
SEQUENCE [Mandatory]
  matchingAlgorithm [Mandatory] : type_nonBlankValue
```

### `type_deliveryCapabilities`

Declaration: complexType; XSD line 2049.

```text
SEQUENCE [Mandatory]
  deliveryChannel [Mandatory, repeatable] : type_deliveryChannel
```

### `type_deliveryChannel`

Declaration: complexType; XSD line 2055.

```text
SEQUENCE [Mandatory]
  channelId [Mandatory] : type_nonBlankValue
  workflowRef [Mandatory, repeatable] : type_profileWorkflowRef
  deliveryMethodSupported [Mandatory] : type_schemeValuePair
  publicationTypeSupported [Mandatory, repeatable] : type_schemeValuePair
  itemFormatSupported [Mandatory, repeatable] : type_schemeValuePair
  downloadMethodSupported [Optional, repeatable] : type_schemeValuePair
  mimeTypeSupported [Optional, repeatable] : type_nonBlankValue
  maximumObjectSize [Optional] : xs:positiveInteger
```

### `type_ebookCapabilities`

Declaration: complexType; XSD line 2068.

```text
SEQUENCE [Mandatory]
  workflowRef [Mandatory, repeatable] : type_profileWorkflowRef
  deliveryChannelRef [Mandatory] : type_nonBlankValue
  CHOICE [Mandatory]
    SEQUENCE [Mandatory]
      protectedEbooks [Mandatory] : type_profileCapabilityValue
      unprotectedEbooks [Optional] : type_profileCapabilityValue
    unprotectedEbooks [Mandatory] : type_profileCapabilityValue
  drmSupported [Optional, repeatable] : type_schemeValuePair
  accessCredentialSupported [Optional] : type_profileCapabilityValue
  printingLimitSupported [Optional] : type_profileCapabilityValue
  copyingLimitSupported [Optional] : type_profileCapabilityValue
  earlyReturnSupported [Optional] : type_profileCapabilityValue
```

### `type_shippingCapabilities`

Declaration: complexType; XSD line 2087.

```text
SEQUENCE [Mandatory]
  workflowRef [Mandatory, repeatable] : type_profileWorkflowRef
  deliveryChannelRef [Optional] : type_nonBlankValue
  trackingNumber [Optional] : type_profileCapabilityValue
  multiplePackages [Optional] : type_profileCapabilityValue
  itemLevelInsurance [Optional] : type_profileCapabilityValue
  alternateDeliveryAddress [Optional] : type_profileCapabilityValue
  prepaidShippingLabel [Optional] : type_profileCapabilityValue
  separateShipment [Optional] : type_profileCapabilityValue
  returnMethodSupported [Optional, repeatable] : type_schemeValuePair
```

### `type_financialCapabilities`

Declaration: complexType; XSD line 2101.

```text
SEQUENCE [Mandatory]
  workflowRef [Mandatory, repeatable] : type_profileWorkflowRef
  currencySupported [Mandatory, repeatable] : type_schemeValuePair
  billingMethodSupported [Optional, repeatable] : type_schemeValuePair
  paymentMethodSupported [Optional, repeatable] : type_schemeValuePair
  prepayment [Optional] : type_profileCapabilityValue
  financialAdjustments [Optional] : type_profileCapabilityValue
  waivers [Optional] : type_profileCapabilityValue
  refunds [Optional] : type_profileCapabilityValue
```

### `type_patronCapabilities`

Declaration: complexType; XSD line 2122.

```text
SEQUENCE [Mandatory]
  workflowRef [Mandatory, repeatable] : type_profileWorkflowRef
  deliveryChannelRef [Optional] : type_nonBlankValue
  supportedPatronModel [Mandatory, repeatable] : type_profilePatronModel
  patronRecordCreation [Optional] : type_profileCapabilityValue
  patronRecordReuse [Optional] : type_profileCapabilityValue
  requiredPatronElement [Optional, repeatable] : type_nonBlankValue
  supportedPatronElement [Optional, repeatable] : type_nonBlankValue
  prohibitedPatronElement [Optional, repeatable] : type_nonBlankValue
  directPatronDelivery [Optional] : type_profileCapabilityValue
  dataRetentionSchedule [Optional, repeatable] : type_dataRetentionSchedule
```

### `type_dataRetentionSchedule`

Declaration: complexType; XSD line 2151.

```text
SEQUENCE [Mandatory]
  dataCategory [Mandatory] : type_schemeValuePair
  retentionTrigger [Mandatory] : type_schemeValuePair
  retentionPeriod [Optional] : type_profileNonnegativeDuration
  disposition [Mandatory] : type_profileRetentionDisposition
  policyURL [Optional] : xs:anyURI
  note [Optional] : xs:string
```

### `type_profileRequirement`

Declaration: complexType; XSD line 2177.

```text
SEQUENCE [Mandatory]
  CHOICE [Mandatory]
    elementPath [Mandatory] : type_nonBlankValue
    SEQUENCE [Mandatory]
      namespace [Mandatory] : xs:anyURI
      rootElement [Mandatory] : xs:NCName
      extensionVersion [Mandatory] : type_extensionVersion
  requirementPurpose [Mandatory] : type_profileRequirementPurpose
  workflowRef [Optional, repeatable] : type_profileWorkflowRef
  serviceType [Optional] : type_profileServiceType
  note [Optional] : xs:string
```

### `type_requestRequirements`

Declaration: complexType; XSD line 2194.

```text
SEQUENCE [Mandatory]
  requirement [Mandatory, repeatable] : type_profileRequirement
  automationRequirements [Optional] : type_automationRequirements
```

### `type_automationRequirements`

Declaration: complexType; XSD line 2201.

```text
SEQUENCE [Mandatory]
  missingInputHandling [Mandatory] : type_profileMissingInputHandling
```

### `type_conversionCapabilities`

Declaration: complexType; XSD line 2207.

```text
SEQUENCE [Mandatory]
  conversion [Mandatory, repeatable] : type_conversion
```

### `type_conversion`

Declaration: complexType; XSD line 2213.

```text
SEQUENCE [Mandatory]
  workflowRef [Mandatory, repeatable] : type_profileWorkflowRef
  deliveryChannelRef [Optional] : type_nonBlankValue
  targetServiceType [Mandatory] : type_profileServiceType
  targetPublicationType [Optional] : type_schemeValuePair
  targetItemFormat [Optional] : type_schemeValuePair
  alternativeEdition [Optional] : type_profileCapabilityValue
  CHOICE [Mandatory]
    SEQUENCE [Mandatory]
      conditionalConversion [Mandatory] : type_profileCapabilityValue
      linkedRetry [Optional] : type_profileCapabilityValue
    linkedRetry [Mandatory] : type_profileCapabilityValue
```

### `type_undoCapabilities`

Declaration: complexType; XSD line 2231.

```text
SEQUENCE [Mandatory]
  workflowRef [Mandatory, repeatable] : type_profileWorkflowRef
  deliveryChannelRef [Optional] : type_nonBlankValue
  undoEventSupported [Mandatory, repeatable] : type_schemeValuePair
```

### `type_brokerCapabilities`

Declaration: complexType; XSD line 2239.

```text
SEQUENCE [Mandatory]
  workflowRef [Optional, repeatable] : type_profileWorkflowRef
  supplierReviewInfo [Optional] : type_profileCapabilityValue
  reportedStatusInfo [Optional] : type_profileCapabilityValue
  scopedStatusRequest [Optional] : type_profileCapabilityValue
  scopedNotification [Optional] : type_profileCapabilityValue
  supplierReviewInterval [Optional] : type_profileCapabilityValue
  lateResponseHandlingSupported [Optional, repeatable] : type_lateResponseHandling
  scopeTypeSupported [Optional, repeatable] : type_scopeType
```

### `type_openCodesSupported`

Declaration: complexType; XSD line 2252.

```text
SEQUENCE [Mandatory]
  codeList [Mandatory, repeatable] : type_codeList
```

### `type_codeList`

Declaration: complexType; XSD line 2258.

```text
SEQUENCE [Mandatory]
  name [Mandatory] : type_nonBlankValue
  scheme [Optional] : xs:anyURI
  workflowRef [Optional, repeatable] : type_profileWorkflowRef
  CHOICE [Mandatory]
    supportedValue [Mandatory, repeatable] : type_nonBlankValue
    allValuesSupported [Mandatory] : type_profileCapabilityValue
```

### `type_extensionsSupported`

Declaration: complexType; XSD line 2270.

```text
SEQUENCE [Mandatory]
  namespace [Mandatory] : xs:anyURI
  rootElement [Mandatory] : xs:NCName
  extensionVersion [Mandatory] : type_extensionVersion
  messageContext [Mandatory, repeatable] : type_nonBlankValue
  workflowRef [Optional, repeatable] : type_profileWorkflowRef
  schemaURI [Optional] : xs:anyURI
```

### `type_deflectionPolicies`

Declaration: complexType; XSD line 2281.

```text
SEQUENCE [Mandatory]
  deflectionPolicy [Mandatory, repeatable] : type_deflectionPolicy
```

### `type_deflectionPolicy`

Declaration: complexType; XSD line 2287.

```text
SEQUENCE [Mandatory]
  workflowRef [Mandatory, repeatable] : type_profileWorkflowRef
  publicationType [Optional] : type_schemeValuePair
  itemFormat [Optional] : type_schemeValuePair
  serviceConstraint [Optional] : type_schemeValuePair
  note [Optional] : xs:string
  policyURL [Optional] : xs:anyURI
```

## 12. Additional schema declarations

New declarations not yet assigned a thematic group are included here automatically.

### `proposalExpiresAt`

Declaration: element; XSD line 912.

```text
proposalExpiresAt : type_utcDateTime
```

## 13. Closed codes and scalar restrictions

Enumeration values are exhaustive for the relevant closed-code type in the current XSD. Other scalar facets are reproduced as declared. Open codes use the scheme/value mechanism above; their separately maintained vocabulary is not inferred from the XSD.

| Type | Base | Enumerated values or facets | Comparison |
|---|---|---|---|
| `type_replacementStatus` | `xs:string` | `Requested`, `Proposed`, `Approved`, `Purchased`, `Shipped`, `Received`, `Accepted`, `Rejected` | Not compared |
| `type_usageLimit` | `xs:integer` | minInclusive = `-1` | Not compared |
| `type_qPath` | `type_nonBlankValue` |  | Not compared |
| `type_nonBlankURI` | `xs:anyURI` | minLength = `1` | Not compared |
| `type_positiveDayTimeDuration` | `xs:duration` | pattern = `P([0-9]+D)?(T([0-9]+H)?([0-9]+M)?(([0-9]+(\.[0-9]*)?|\.[0-9]+)S)?)?`; minExclusive = `PT0S` | Not compared |
| `type_requestIdRole` | `xs:string` | `Requesting`, `Supplying` | Not compared |
| `type_scopeType` | `xs:string` | `Institution`, `Network` | Not compared |
| `type_reviewStatus` | `xs:string` | `UnderReview`, `WillSupply`, `UnableToSupply`, `AgedOut`, `Withdrawn` | Not compared |
| `type_lateResponseHandling` | `xs:string` | `Reject`, `Notify` | Not compared |
| `type_action` | `xs:string` | `StatusRequest`, `Received`, `Cancel`, `Renew`, `HoldReturn`, `ShippedReturn`, `ShippedForward`, `Notification`, `Lost`, `Damaged`, `Found`, `ClaimReturned`, `AcceptConditions`, `RejectConditions`, `CounterProposal`, `WithdrawConditions`, `Undo`, `UndoAccepted`, `UndoRejected` | Not compared |
| `type_errorType` | `xs:string` | `UnsupportedActionType`, `UnsupportedReasonForMessageType`, `UnrecognisedDataElement`, `UnrecognisedDataValue`, `BadlyFormedMessage`, `UnsupportedMessageType`, `UnsupportedProtocolVersion`, `UnsupportedCapability`, `UnsupportedExtension`, `InvalidDataValue`, `InvalidReference`, `InvalidOperation`, `MessageIdentifierConflict`, `ProcessingFailure`, `AuthorizationFailure`, `MissingRequiredData`, `InvalidDataCombination`, `InvalidExtension` | Not compared |
| `type_extensionVersion` | `xs:token` | minLength = `1` | Not compared |
| `type_extensionProcessingLevel` | `xs:string` | `ignore`, `bestEffort`, `mustUnderstand` | Not compared |
| `type_financialStatus` | `xs:string` | `Outstanding`, `PartiallySettled`, `Settled`, `Disputed`, `ClosedExternally` | Not compared |
| `type_financialObligationStatus` | `xs:string` | `Outstanding`, `PartiallySettled`, `Settled`, `Disputed`, `PartiallyWaived`, `Waived`, `WrittenOff` | Not compared |
| `type_paymentStatus` | `xs:string` | `Pending`, `Authorized`, `InProcess`, `PartiallyPaid`, `Paid`, `Declined`, `Failed`, `PartiallyRefunded`, `Refunded`, `Reversed` | Not compared |
| `type_errorSeverity` | `xs:string` | `WARNING`, `ERROR` | Not compared |
| `type_messageStatus` | `xs:string` | `OK`, `WARNING`, `ERROR` | Not compared |
| `type_preferredEdition` | `xs:string` | `MostRecentEdition`, `ThisEdition`, `AnyEdition` | Not compared |
| `type_reasonForMessage` | `xs:string` | `RequestResponse`, `StatusRequestResponse`, `RenewResponse`, `CancelResponse`, `StatusChange`, `Notification`, `Found`, `ConditionsAccepted`, `ConditionsRejected`, `CounterProposal`, `ConditionsWithdrawn`, `Undo`, `UndoAccepted`, `UndoRejected`, `CorrectedDelivery`, `TransferAccepted`, `TransferRejected` | Not compared |
| `type_requestType` | `xs:string` | `New`, `Retry`, `Reminder` | Not compared |
| `type_requestSubType` | `xs:string` | `BookingRequest`, `MultipleItemRequest`, `PatronRequest`, `TransferRequest`, `SupplyingLibrarysChoice` | Not compared |
| `type_serviceType` | `xs:string` | `Copy`, `Loan`, `CopyOrLoan` | Not compared |
| `type_status` | `xs:string` | `RequestReceived`, `ExpectToSupply`, `WillSupply`, `Loaned`, `PartiallyLoaned`, `PartiallyReturned`, `Overdue`, `DeclaredLost`, `Recalled`, `RetryPossible`, `RetryAccepted`, `Unfilled`, `HoldReturn`, `ReleaseHoldReturn`, `CopyCompleted`, `LoanCompleted`, `CompletedWithoutReturn`, `Cancelled`, `ConditionsPending`, `CounterConditionsPending` | Not compared |
| `type_yesNo` | `xs:string` | `Y`, `N` | Not compared |
| `type_utcDateTime` | `xs:dateTime` | pattern = `\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z` | Not compared |
| `type_profileAuthenticationModel` | `xs:string` | `OAuth2`, `PKI`, `OpenIDFederation` | Not compared |
| `type_credentialAuthorityScope` | `xs:string` | `Platform`, `Network`, `Institution` | Not compared |
| `type_profileCapabilityValue` | `xs:string` | `Supported`, `SupportedNotNormallyUsed` | Not compared |
| `type_profileWorkflowRef` | `xs:string` | `BorrowingCopy`, `BorrowingLoan`, `LendingCopy`, `LendingLoan`, `TransferRequest` | Not compared |
| `type_profileServiceType` | `type_serviceType` | `Copy`, `Loan` | Not compared |
| `type_profileOriginatingAction` | `type_action` | `Received`, `ShippedReturn`, `Notification` | Not compared |
| `type_profilePatronModel` | `xs:string` | `Institutional`, `Pseudonymous`, `IdentifiedPatron` | Not compared |
| `type_profileNonnegativeDuration` | `xs:duration` | pattern = `P.*` | Not compared |
| `type_profileRetentionDisposition` | `xs:string` | `Delete`, `Anonymize`, `RetainIndefinitely` | Not compared |
| `type_profileRequirementPurpose` | `xs:string` | `Acceptance`, `Automation` | Not compared |
| `type_profileMissingInputHandling` | `xs:string` | `Derive`, `ManualReview`, `Reject` | Not compared |

## 14. Outstanding review

The schema is a cumulative proposal, not a ratified standard. Review profile confirmation, TTL prose, conditional completeness, error and extension semantics, open-code registry reconciliation and legacy examples against the consolidated candidate. These structural references do not replace the topic-specific normative drafts.

## 15. Updating this reference

Regenerate both references from the same consolidated schema revision using `generate_core_reference.py`. Review semantic notes independently. New named definitions not yet mapped to a subject section are included under Additional schema declarations.
