# Shipping and tracking

**ISO 18626:2027 — Working draft v0.1, 29 December 2026**  
**Schema baseline:** `ISO-18626-2027-ebookLending.xsd`.  
**Candidate schema:** `ISO-18626-2027-shippingTracking.xsd`.  
**Status:** Clauses 1–8 are proposed normative text; Annexes A–C are informative. No new fulfillment status, action or reasonForMessage is introduced. New open-code values are candidates for vocabulary review.

## 1 Scope

This clause specifies the communication of shipping instructions, physical dispatches, package composition, tracking identifiers, prepaid shipping labels, insurance coverage and delivery and return destinations for resource-sharing transactions. Shipping information SHALL NOT constitute an independent transaction, a financial account or a second fulfillment state model.

Carrier booking, carrier selection, rate calculation, label generation, real-time carrier tracking, tracking identifier correction, customs declaration processing, carrier rerouting and insurance procurement and claims processing are outside the scope of this standard. The protocol SHALL NOT prescribe which agency purchases insurance or obtains a shipping label.

## 2 Delivery and return destinations

### 2.1 Physical address

The same physical address structure SHALL be available wherever the physicalAddress element is used. The existing address elements are retained and the named type `type_physicalAddress` adds the following optional elements, in the order shown, following country.

| Element | Occurrence | Semantics |
|---|---|---|
| name | 0..1 | Name of the recipient, institution, department or service point at the address. |
| contactName | 0..1 | Name of an individual contact at the address. |
| phone | 0..1 | Telephone number associated with the address, including any international prefix or extension. |
| libraryCode | 0..1 | Local library, branch or service-point code associated with the physical destination, using the scheme/value mechanism. |

A libraryCode identifies the destination within the assigning system or namespace. Where a code is not globally unambiguous, the sender SHALL communicate its scheme or use an established shared context that establishes its meaning. A recipient SHALL NOT substitute an unrecognized local code for the communicated address, infer an ISIL from it or use it as evidence of authentication, authorization, transaction ownership or financial responsibility. A receiving agency MAY map a recognized code to its local service point. No directory access SHALL be required solely to interpret a complete communicated physical address. Telephone numbers SHALL be represented as strings; no particular national format is required.

These optional elements apply equally to requestedDeliveryInfo/address/physicalAddress, deliveryInfo/address/physicalAddress, returnInfo/physicalAddress, requestingAgencyInfo, patronInfo, billingInfo, replacementDeliveryAddress and other uses of physicalAddress. The existing returnInfo/name and agency-level names retain their meanings. Where the address-specific name is present, it SHALL identify the recipient at that destination and SHALL take precedence over a general name for addressing that shipment. If absent, the relevant existing name MAY be used. The same information need not be repeated in both locations.

### 2.2 Address authority

Where a transaction-specific delivery or return address has been communicated and established for fulfillment, that address SHALL take precedence over corresponding address information maintained in a local agency directory. A transaction-specific destination SHALL NOT be disregarded solely because it differs from the address associated with an agency identifier. An agency SHALL NOT infer delivery authority from a descriptive agency address alone.

| Structure | Meaning |
|---|---|
| requestingAgencyInfo/address | Descriptive requester contact or address information. |
| requestedDeliveryInfo/address | Requested delivery destination; where alternatives are provided, the applicable established destination SHALL be used. |
| deliveryInfo/address | Actual destination to which the material was dispatched, where communicated. |
| returnInfo/physicalAddress | Supplier-designated return destination. |
| replacementInfo/replacementDeliveryAddress | Destination designated for replacement material; distinct from return of the original loan. |

If a communicated destination cannot be used, the supplying agency SHALL communicate the inability to fulfill that delivery instruction and, where a material change is proposed, use the applicable conditional negotiation workflow before dispatch. General agency information SHALL NOT silently replace an established delivery instruction. A different shipping or return address SHALL NOT change the requesting or supplying agency identifier, protocol routing, responsibility for fulfillment or financial responsibility.

The requesting agency MAY identify a branch, pickup desk or service point as a requested delivery destination, using the physical address and, where available, libraryCode. Where the shipment is delivered directly to the intended patron pickup location, that structure identifies the pickup location without a separate element. Where a library receives material centrally and subsequently transfers it to another location for patron pickup, the delivery destination and patron pickup location SHALL NOT be conflated. Internal circulation and transfer arrangements are outside this clause. A separate pickup location identifier for a location that is not a shipment destination is not introduced by this amendment.

### 2.3 Direct to patron

The requesting agency MAY request direct-to-patron delivery using patronInfo/sendToPatron and the corresponding authorized destination information. The supplying agency SHALL communicate deliveryInfo/sentToPatron when reporting actual direct-to-patron dispatch. A request for direct delivery SHALL NOT establish that delivery occurred. Where direct delivery is an agreed requirement, a change to library delivery SHALL be agreed before dispatch.

The requesting agency retains its interagency responsibilities. Where a patron returns material directly to the supplying agency, the requesting agency MAY report known shipment or receipt information as applicable, without asserting an event it has not established. Receipt by the requesting agency SHALL NOT be inferred from patron delivery. Personal contact information SHALL be limited to that necessary for the authorized delivery and SHALL NOT be required merely to support electronic lending or local pickup.

### 2.4 Revised instructions

An acknowledgment of revised delivery instructions SHALL NOT constitute agreement to them or evidence that shipment has been redirected. Where revised instructions materially change accepted terms, the applicable conditional negotiation workflow SHALL be used before acting on those changes. Carrier intervention after dispatch is outside the scope of this standard.

## 3 Dispatch and tracking

The existing deliveryInfo/dateSent SHALL identify the actual outbound dispatch event. ShippingInfo MAY communicate the courier and one or more tracking identifiers or structured packageInfo under the established multi-volume workflow. The flat and structured courier/tracking forms SHALL NOT be combined in the same shippingInfo. PackageInfo SHALL identify the physical items in each package in the applicable dispatch event; a package MAY include items associated with other transactions, but only the items associated with the current transaction SHALL be reported. The same tracking identifier MAY occur in several transactions and SHALL NOT be used as a unique transaction or item identifier.

A carrier tracking identifier SHALL NOT alone establish that dispatch, receipt or return has occurred. In structured processing the relevant physical item identifiers SHALL be used to correlate dispatch, receipt and return events. Where material is shipped in successive packages, each dispatch SHALL report the physical items dispatched in that event. The existing aggregate fulfillment status rules apply; shipment count SHALL NOT determine fulfillment status.

The requesting agency MAY communicate known return shipment information using ShippedReturn and shippingInfo, with itemRefs for the physical items dispatched under the structured multi-volume workflow. The supplying agency SHALL report actual return receipt independently of the return dispatch notice. Under the existing ShippedForward action, shippingInfo MAY identify the onward shipment and itemRefs MAY identify previously dispatched physical items forwarded in that event. A forwarding report SHALL NOT be interpreted as a second supplier fulfillment event or as a return receipt. Known prior shipment details SHALL be preserved as separate event history; a tracking number for an onward leg SHALL NOT be interpreted as a correction to an earlier tracking number. No additional forwarding status or shipment-leg model is introduced.

## 4 Prepaid shipping labels

A shipping label MAY be communicated as a reference to a retrievable, already-generated prepaid label. Each occurrence of shippingLabel SHALL identify one label.

| Element | Occurrence | Semantics |
|---|---|---|
| URL | 1 | Nonblank URI identifying the retrievable label; SHALL be an operative retrieval location for the intended recipient. |
| courierName | 0..1 | Courier associated with the label, using the existing open-code convention. |
| trackingId | 0..1 | Tracking identifier assigned to that label, where known. |

ShippingLabel is repeatable in the following contexts.

| Message context | Location | Direction of the intended shipment |
|---|---|---|
| Request | requestedDeliveryInfo/shippingLabel | Requester-provided label for outbound supply using that delivery alternative. |
| Requesting Agency Message, action Notification | shippingLabel | Requester-provided outbound label made available after the initial request. |
| Supplying Agency Message | returnInfo/shippingLabel | Supplier-provided label for return of original loaned material. |

Each label with a tracking identifier SHALL identify the corresponding intended transport. A sender MAY provide multiple labels for distinct intended packages without assigning package identities before dispatch. Once a structured shipment is dispatched, actual package membership SHALL be reported using packageInfo; a label by itself SHALL NOT identify physical item membership or establish that an item has been dispatched. The receiving agency SHALL NOT infer which items are in an intended package solely from the order of label occurrences. A label associated with a delivery alternative SHALL NOT be applied to a different destination without agreement or confirmation that the label is valid for that destination.

A message solely providing or updating label availability SHALL NOT establish dispatch, return, receipt, change to fulfillment status or a financial assessment. A supplier MAY provide a return label by Notification with returnInfo and no statusInfo where no status or date changes and no other workflow requires it. A subsequent message containing only a return label SHALL NOT implicitly change the established return destination. A successful protocol confirmation SHALL NOT of itself establish label use or carrier acceptance. The label URL and any credentials embedded therein SHALL be communicated only to authorized recipients through confidential communication. A label or the provision of its URL SHALL NOT itself establish responsibility for a charge; applicable financial terms and actual charges are communicated separately.

## 5 Insurance

### 5.1 Required and actual coverage

Insurance requirements and actual coverage are distinct. Required coverage MAY be negotiated through conditionInfo, including the existing InsuranceCoverage financial condition for a required monetary coverage amount. The Insurance cost type describes a premium or charge, not coverage. A recommendation or requirement for a particular insurance carrier MAY be communicated as part of the conditional negotiation. Parameterized carrier or item-specific coverage requirements that cannot be represented unambiguously by existing fields MAY use the established extension mechanism, subject to appropriate processing-level rules. The protocol SHALL NOT assign responsibility for finding an insurance provider merely because an agency ships the material. Agreed terms SHALL establish any applicable obligations.

### 5.2 Item-level insurance information

Where actual coverage is communicated for an identified physical item, the agency MAY include repeatable insuranceInfo within shippingInfo.

| Element | Occurrence | Semantics |
|---|---|---|
| itemId | 1 | Previously established or concurrently communicated supplier-assigned physical item identifier; a barcode is not required. |
| insuranceCarrier | 0..1 | Name or identifier of the insurance provider, not the shipping courier. |
| insuredValue | 0..1 | Monetary coverage amount for this item, using the existing currencyCode/monetaryValue structure. |
| policyNumber | 0..1 | Identifier or reference to the applicable insurance policy or coverage. |
| trackingId | 0..1 | Courier tracking identifier for the covered shipment, where known. |

Where supplied, insuredValue SHALL be nonnegative and SHALL identify the currency of the actual coverage amount. Coverage currency is not necessarily the currency of the resource-sharing financial transaction. At least one coverage detail in addition to itemId SHALL be communicated. An insuredValue SHALL NOT be interpreted as the insurance premium, replacement cost, loss liability or assessed financial charge.

InsuranceInfo MAY be included with an outbound dispatch, return shipment or onward shipment. Its itemId SHALL identify a physical item in the corresponding event. A coverage-only Notification MAY identify an already-reported shipment by the item and applicable shipment identifiers; it SHALL NOT be treated as a new dispatch. Where the item's shipment cannot be identified unambiguously, additional clarification SHALL be obtained. Where trackingId is present in both insuranceInfo and the corresponding shipment description, the insurance trackingId SHALL refer to that item's actual shipment. If packageInfo is supplied, the item SHALL be in the corresponding package. Multiple physical items MAY share a tracking identifier or policy number while having different insured values. The same physical item MAY have distinct coverage for distinct shipment events. An item covered by a policy without a tracking identifier MAY still be reported by itemId.

For an ordinary single-item loan without a barcode, the supplier MAY assign and communicate a transaction-scoped identifier using deliveryInfo/itemId. Such an identifier SHALL remain stable for the original physical item. InsuranceInfo SHALL NOT manufacture an item identity from a tracking number. Existing insurance, insuranceThirdParty, thirdPartyName and insuranceCosts fields retain their legacy shipment-level meanings. Where item-level coverage and legacy summary information are both provided, they SHALL NOT conflict. Assessed insurance premiums SHALL be accounted for through financialInfo under the applicable financial workflow, without double counting legacy insuranceCosts. No package-level or item-level financial account is introduced.

## 6 Separate shipment requirements

A supplying agency MAY communicate separate shipment requirements as lending conditions using the existing conditionInfo/lendingConditions/loanCondition structure. The proposed open-code values below express distinct requirements.

| Code | Semantics |
|---|---|
| ShipSeparately | The physical material for this transaction SHALL NOT be consolidated in a package with material from other transactions. |
| ShipItemsIndividually | Each physical item of the transaction SHALL be packaged separately from every other physical item of that transaction. |

Where both are agreed, each physical item SHALL have an individual package and that package SHALL NOT be consolidated with other transactions' material. ShipItemsIndividually alone does not prohibit consolidation with material from other transactions. These restrictions apply to outbound and return transport unless the agreed terms expressly limit their scope. A shipping restriction SHALL NOT require a separate transaction for each volume. A bound-with constituting one physical item SHALL be treated as one physical item, irrespective of the number of bibliographic units it contains. In structured processing, packageInfo SHALL accurately report the package composition. A package containing only one physical item of the current transaction is not, by itself, evidence that no other transaction's items share the package.

## 7 Transportation delays and loss

An agency MAY communicate a delay at customs using the existing Notification mechanism. Such a delay SHALL NOT of itself cause a fulfillment status transition or a declaration of loss. Where the supplying agency communicates a revised expectedDeliveryDate, statusInfo SHALL include the actual fulfillment status and its established lastChange under the existing statusInfo rules. A delay MAY be reported even when no revised date is known; where no other statusInfo is required, it MAY be omitted.

Where the supplying agency determines that a shipment has been lost at customs and declares the loss, the existing DeclaredLost status and the applicable lostInfo/lostReason value DeclaredLostAtCustoms SHALL be used. A delay SHALL NOT be interpreted as a declaration of loss. The established lost and damaged workflows govern loss, recovery, replacement and any financial resolution. A structured notification reason DelayedAtCustoms is a candidate for the notification vocabulary; until such a mechanism is defined, the existing Notification note conveys the reason.

## 8 Confirmations and changes to fulfillment

A processing failure relating to a message, label, coverage report, forwarding event or shipment instruction SHALL NOT in itself constitute a fulfillment status or fulfillment status transition. Failure to process a message SHALL NOT replace an otherwise applicable fulfillment status. A successful confirmation SHALL NOT of itself establish successful execution, dispatch, receipt, or delivery to a downstream agency. Where the fulfillment actually changes, the applicable fulfillment status SHALL be communicated independently of the processing failure. No generic Error fulfillment status is introduced.

---

## Annex A (informative) — Complete message examples

The following examples use fictitious addresses, identifiers, URLs, carriers and contact data. Ordinary corresponding confirmations are omitted for brevity. The examples show a multi-volume loan and alternatives; they are not all successive events. International customs examples are hypothetical alternatives to the illustrated domestic shipment.

### A.1 Request with an alternate delivery and pickup destination and prepaid outbound labels

The requested delivery address is the actual pickup service point. Its local ILS code is scoped to the assigning namespace. Two prepaid labels are supplied before dispatch; no item-to-package allocation is implied.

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
      <timestamp>2027-01-04T12:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10001</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in material culture</title>
      <requestedItems>
        <requestedItem>
          <volume>1</volume>
        </requestedItem>
        <requestedItem>
          <volume>2</volume>
        </requestedItem>
      </requestedItems>
    </bibliographicInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Street</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>Archives Reading Room</name>
          <contactName>Resource Sharing Desk</contactName>
          <phone>+1 212 555 0100</phone>
          <libraryCode ill:scheme="https://example.org/ils/library-codes">ARCH</libraryCode>
        </physicalAddress>
      </address>
      <shippingLabel>
        <URL>https://example.org/labels/OUT-1.pdf</URL>
        <courierName>Example Courier</courierName>
        <trackingId>OUT-1</trackingId>
      </shippingLabel>
      <shippingLabel>
        <URL>https://example.org/labels/OUT-2.pdf</URL>
        <courierName>Example Courier</courierName>
        <trackingId>OUT-2</trackingId>
      </shippingLabel>
    </requestedDeliveryInfo>
  </request>
</ISO18626Message>
```

### A.2 Supplier proposes shipping conditions

The proposed coverage amount is a required amount, not a premium; the parties agree on responsibility for obtaining coverage outside the protocol. The proposed individual and separate packaging conditions apply in both directions.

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
      <timestamp>2027-01-04T13:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-S20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>ConditionsPending</status>
      <lastChange>2027-01-04T13:00:00Z</lastChange>
    </statusInfo>
    <conditionInfo>
      <conditionSetId>COND-S1</conditionSetId>
      <proposalExpiresAt>2027-01-05T12:00:00Z</proposalExpiresAt>
      <lendingConditions>
        <loanCondition>ShipSeparately</loanCondition>
        <loanCondition>ShipItemsIndividually</loanCondition>
      </lendingConditions>
      <financialConditions>
        <financialCondition>
          <costType>InsuranceCoverage</costType>
          <amount>
            <currencyCode>USD</currencyCode>
            <monetaryValue>2500</monetaryValue>
          </amount>
        </financialCondition>
      </financialConditions>
    </conditionInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.3 Requester accepts the conditions

Acceptance refers to the existing condition set and original request.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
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
      <timestamp>2027-01-04T13:30:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-S20001</supplyingAgencyRequestId>
    </header>
    <action>AcceptConditions</action>
    <conditionSetId>COND-S1</conditionSetId>
  </requestingAgencyMessage>
</ISO18626Message>
```

### A.4 Supplier dispatches two separately insured physical items

The two items share a policy but have different coverage values and tracking identifiers. They have completed agreed scope on dispatch. The actual destination is communicated; destination data does not replace agency identity.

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
      <timestamp>2027-01-05T15:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-S20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-02-01T15:00:00Z</dueDate>
      <lastChange>2027-01-05T15:00:00Z</lastChange>
    </statusInfo>
    <deliveryInfo>
      <dateSent>2027-01-05T15:00:00Z</dateSent>
      <itemInfo>
        <itemId>VOL-A</itemId>
        <bibliographicUnit>
          <volume>1</volume>
        </bibliographicUnit>
      </itemInfo>
      <itemInfo>
        <itemId>VOL-B</itemId>
        <bibliographicUnit>
          <volume>2</volume>
        </bibliographicUnit>
      </itemInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Street</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>Archives Reading Room</name>
          <contactName>Resource Sharing Desk</contactName>
          <phone>+1 212 555 0100</phone>
          <libraryCode ill:scheme="https://example.org/ils/library-codes">ARCH</libraryCode>
        </physicalAddress>
      </address>
      <sentToPatron>N</sentToPatron>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <shippingInfo>
      <packageInfo>
        <courierName>Example Courier</courierName>
        <trackingId>OUT-1</trackingId>
        <itemId>VOL-A</itemId>
      </packageInfo>
      <packageInfo>
        <courierName>Example Courier</courierName>
        <trackingId>OUT-2</trackingId>
        <itemId>VOL-B</itemId>
      </packageInfo>
      <insuranceInfo>
        <itemId>VOL-A</itemId>
        <insuranceCarrier>Example Insurance</insuranceCarrier>
        <insuredValue>
          <currencyCode>USD</currencyCode>
          <monetaryValue>1500</monetaryValue>
        </insuredValue>
        <policyNumber>POL-001</policyNumber>
        <trackingId>OUT-1</trackingId>
      </insuranceInfo>
      <insuranceInfo>
        <itemId>VOL-B</itemId>
        <insuranceCarrier>Example Insurance</insuranceCarrier>
        <insuredValue>
          <currencyCode>USD</currencyCode>
          <monetaryValue>1000</monetaryValue>
        </insuredValue>
        <policyNumber>POL-001</policyNumber>
        <trackingId>OUT-2</trackingId>
      </insuranceInfo>
    </shippingInfo>
    <returnInfo>
      <physicalAddress>
        <line1>100 Example Street</line1>
        <locality>New York</locality>
        <postalCode>10001</postalCode>
        <region>NY</region>
        <country>US</country>
        <name>Supplier ILL Returns</name>
        <contactName>Resource Sharing Desk</contactName>
        <libraryCode ill:scheme="https://example.org/ils/library-codes">ILL-RET</libraryCode>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.5 Supplier supplies prepaid return labels later

A label-only notification leaves the previously designated return address, status and dates unchanged.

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
      <timestamp>2027-01-06T12:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-S20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
    </messageInfo>
    <returnInfo>
      <shippingLabel>
        <URL>https://example.org/labels/RET-1.pdf</URL>
        <courierName>Example Courier</courierName>
        <trackingId>RET-1</trackingId>
      </shippingLabel>
      <shippingLabel>
        <URL>https://example.org/labels/RET-2.pdf</URL>
        <courierName>Example Courier</courierName>
        <trackingId>RET-2</trackingId>
      </shippingLabel>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.6 Requester dispatches one item for return

The requester reports the actual return shipment for VOL-A. The supplier does not yet report PartiallyReturned because it has not received the item.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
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
      <timestamp>2027-01-25T12:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-S20001</supplyingAgencyRequestId>
    </header>
    <action>ShippedReturn</action>
    <itemRefs>
      <itemId>VOL-A</itemId>
    </itemRefs>
    <shippingInfo>
      <packageInfo>
        <courierName>Example Courier</courierName>
        <trackingId>RET-1</trackingId>
        <itemId>VOL-A</itemId>
      </packageInfo>
      <insuranceInfo>
        <itemId>VOL-A</itemId>
        <insuranceCarrier>Example Insurance</insuranceCarrier>
        <insuredValue>
          <currencyCode>USD</currencyCode>
          <monetaryValue>1500</monetaryValue>
        </insuredValue>
        <policyNumber>POL-001</policyNumber>
        <trackingId>RET-1</trackingId>
      </insuranceInfo>
    </shippingInfo>
  </requestingAgencyMessage>
</ISO18626Message>
```

### A.7 Alternative: requester supplies an outbound label after initial request

Alternative to providing the label with A.1; this is not evidence of supplier dispatch.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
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
      <timestamp>2027-01-04T14:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-S20001</supplyingAgencyRequestId>
    </header>
    <action>Notification</action>
    <shippingLabel>
      <URL>https://example.org/labels/OUT-1.pdf</URL>
      <courierName>Example Courier</courierName>
      <trackingId>OUT-1</trackingId>
    </shippingLabel>
    <shippingLabel>
      <URL>https://example.org/labels/OUT-2.pdf</URL>
      <courierName>Example Courier</courierName>
      <trackingId>OUT-2</trackingId>
    </shippingLabel>
  </requestingAgencyMessage>
</ISO18626Message>
```

### A.8 Alternative: customs delay with no new expected arrival date

A note conveys the delay pending the broader structured notification review. The existing status is not repeated.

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
      <timestamp>2027-01-07T12:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-S20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Package OUT-1 delayed at customs; revised arrival date unknown.</note>
    </messageInfo>
    <itemRefs>
      <itemId>VOL-A</itemId>
    </itemRefs>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.9 Alternative: customs delay with revised expected arrival date

Expected delivery date is revised; Loaned and lastChange remain the values established at dispatch.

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
      <timestamp>2027-01-07T12:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-S20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Package OUT-1 delayed at customs.</note>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <expectedDeliveryDate>2027-01-15T12:00:00Z</expectedDeliveryDate>
      <dueDate>2027-02-01T15:00:00Z</dueDate>
      <lastChange>2027-01-05T15:00:00Z</lastChange>
    </statusInfo>
    <itemRefs>
      <itemId>VOL-A</itemId>
    </itemRefs>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.10 Alternative: supplier declares loss at customs

Loss is reported using the existing transaction-level status and affected item reference; the notification in A.8 or A.9 does not, by itself, lead to a declaration of loss.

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
      <timestamp>2027-01-15T12:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-S20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>DeclaredLost</status>
      <lastChange>2027-01-15T12:00:00Z</lastChange>
    </statusInfo>
    <lostInfo>
      <itemRefs>
        <itemId>VOL-A</itemId>
      </itemRefs>
      <lostReason>DeclaredLostAtCustoms</lostReason>
    </lostInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### A.11 Alternative: onward shipment report

Requester forwards the previously dispatched physical item; tracking of the outbound event remains intact. This example is an alternative to return shipment, not a further fulfillment event.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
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
      <timestamp>2027-01-09T12:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-S20001</supplyingAgencyRequestId>
    </header>
    <action>ShippedForward</action>
    <itemRefs>
      <itemId>VOL-A</itemId>
    </itemRefs>
    <shippingInfo>
      <packageInfo>
        <courierName>Example Courier</courierName>
        <trackingId>FORWARD-1</trackingId>
        <itemId>VOL-A</itemId>
      </packageInfo>
    </shippingInfo>
  </requestingAgencyMessage>
</ISO18626Message>
```

### A.12 Separate transaction: direct-to-patron request

In this separate transaction, the requesting agency supplies an authorized delivery destination and opaque patron reference. The delivery address is not the requesting institution's directory address. The patron's telephone number and local library code are omitted.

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
      <timestamp>2027-01-04T12:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10002</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in material culture</title>
      <requestedItems>
        <requestedItem>
          <volume>1</volume>
        </requestedItem>
        <requestedItem>
          <volume>2</volume>
        </requestedItem>
      </requestedItems>
    </bibliographicInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>12 Fictional Avenue</line1>
          <locality>New York</locality>
          <region>NY</region>
          <country>US</country>
          <name>Example Patron</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <patronInfo>
      <patronId>opaque-patron-02</patronId>
      <sendToPatron>Y</sendToPatron>
    </patronInfo>
  </request>
</ISO18626Message>
```

### A.13 Direct-to-patron dispatch

The supplying agency reports actual dispatch directly to the patron. The same requesting agency remains responsible for the transaction. A flat courier/tracking report is sufficient where package composition is not described.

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
      <timestamp>2027-01-05T15:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-S10002</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-S20002</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-02-01T15:00:00Z</dueDate>
      <lastChange>2027-01-05T15:00:00Z</lastChange>
    </statusInfo>
    <deliveryInfo>
      <dateSent>2027-01-05T15:00:00Z</dateSent>
      <itemInfo>
        <itemId>VOL-A</itemId>
        <bibliographicUnit>
          <volume>1</volume>
        </bibliographicUnit>
      </itemInfo>
      <itemInfo>
        <itemId>VOL-B</itemId>
        <bibliographicUnit>
          <volume>2</volume>
        </bibliographicUnit>
      </itemInfo>
      <address>
        <physicalAddress>
          <line1>12 Fictional Avenue</line1>
          <locality>New York</locality>
          <region>NY</region>
          <country>US</country>
          <name>Example Patron</name>
        </physicalAddress>
      </address>
      <sentToPatron>Y</sentToPatron>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <shippingInfo>
      <courierName>Example Courier</courierName>
      <trackingId>PATRON-02</trackingId>
    </shippingInfo>
    <returnInfo>
      <physicalAddress>
        <line1>100 Example Street</line1>
        <locality>New York</locality>
        <postalCode>10001</postalCode>
        <region>NY</region>
        <country>US</country>
        <name>Supplier ILL Returns</name>
        <contactName>Resource Sharing Desk</contactName>
        <libraryCode ill:scheme="https://example.org/ils/library-codes">ILL-RET</libraryCode>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

## Annex B (informative) — Schema and implementation review

| Change | Candidate XSD disposition |
|---|---|
| Reusable address | Named type_physicalAddress; existing physicalAddress element references it; optional name/contactName/phone/libraryCode appended in order. |
| Prepaid labels | Global shippingLabel, type_shippingLabel and type_nonBlankURI; repeated in requestedDeliveryInfo, returnInfo and requestingAgencyMessage. |
| Item-level coverage | Global insuranceInfo, type_insuranceInfo; repeated in shippingInfo after legacy insuranceCosts and before extensions. |
| Separate transport | ShipSeparately and ShipItemsIndividually candidate open loanCondition codes, no XSD enumeration. |
| Customs | Existing Notification and DeclaredLost workflow; DelayedAtCustoms candidate reason deferred to notification review. |
| Existing closed codes | No new status, action, reasonForMessage or serviceType. |

The XSD validates structure, order and cardinality. Application rules include identifying the applicable address, whether a code namespace is understood, meaningful insurance details, nonnegative coverage value, shipment correlation, package membership and applicability of conditions. The XSD does not establish label availability, insurance validity or carrier dispatch. The old returnInfo/name, flat courier/tracking form, aggregate insurance and replacement shipment grammar remain valid; optional new address fields also apply to replacement destinations. Existing replacement shipment tracking stays separate from the original item identifiers.

Questions for committee review: open-code spelling and definitions; direction-specific scope and structured insurance carrier recommendation or per-item coverage terms in conditional completeness review; independently identified patron pickup location when different from the physical delivery destination; address/contact disclosure and actual-agency identity in broker review; treatment of earlier label references when subsequently replaced, without prescribing carrier corrections; generic structured notification reasons and asynchronous errors.

## Annex C (informative) — Traceability to CrossLink committee feedback

| Concern | Shipping amendment relevance | Remaining work |
|---|---|---|
| CL-01 | Separation and coverage use existing same-transaction conditionals. | Parameterized carrier, item-specific coverage and revised delivery terms in the conditional completeness review. |
| CL-02 | Destination code and address are distinct from agency identifiers. | Actual requesting agency code in broker scope. |
| CL-03 | Shared physicalAddress and transaction-specific destination precedence address the pull-slip/directory conflict. | Add descriptive supplierInfo address, authority and disclosure in broker scope. |
| CL-04 | Actual destination does not establish actual supplying agency. | Broker supplierInfo on supplyingAgencyMessage. |
| CL-05 | Shipping, forwarding and label failures illustrate asynchronous event correlation. | General two-way error reporting, not an Error fulfillment status. |
| CL-06 | Confirmation does not establish dispatch, receipt, label use or agreement. | General confirmation contract and broker handoff semantics. |
| CL-07 | No new error codes. Customs delay is a notification, not necessarily an error. | Open error and notification vocabulary and malformed-message contract. |
| CL-08 | Label-only notifications and delays without revised date may omit statusInfo. | Committee approval and implementer-profile verification of already implemented amendment. |

Shipping amendment conformance scenarios should include direct and brokered delivery with a transaction destination different from the local directory, recognized and unrecognized local library codes, prepaid labels before dispatch in both directions, multiple packages sharing a policy, no tracking value for an insured item, package membership, return receipts, forwarding, no status change on customs delay and no automatic financial assessment from declared coverage.
