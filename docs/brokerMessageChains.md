# Broker message chains — scoped communications, successful and unsuccessful fulfillment

**ISO 18626:2027 — Consolidated informative examples v0.2, 29 December 2026**  
**Companion:** broker.md (consolidated first draft).  
**Baseline:** ISO-18626-2027-shippingTracking.xsd.

These are hypothetical complete XML message envelopes with proposed fields, not schema-valid examples against the current XSD. Actual network arrangements, symbols, scheme URIs, transaction references, dates and outcomes are illustrative. Assume authorized transparent disclosure and agreed cross-network selection. The New School is the originating requester; PALCI and IDS and their six candidates are the eight supply-side nodes.

Proposed structures and element placement follow broker.md. The supplierReviewInterval is an elapsed duration, not a timestamp; review notifications use supplierReviewInfo, and relayed fulfillment status uses reportedStatusInfo. Protocol confirmations are omitted except where useful for the timing example. Confirmation is not a business decision. All times are UTC; addresses, contacts, identifiers and values are illustrative. The original needBeforeDate is preserved. A network-directed interval is an allocation for institutional selection, not an overall network timer. The common and alternative paths are distinct scenarios.

## 1. Transaction identifier map

| Leg | Requesting party | Supplying party | Requesting request ID | Supplying request ID |
|---|---|---|---|---|

| L1 | The New School | PALCI | TNS-ILL-10001 | PALCI-50001 |

| L2 | PALCI | Temple University | PALCI-OUT-51001 | TEMPLE-51001 |

| L3 | PALCI | Penn State | PALCI-OUT-51002 | PENN-51002 |

| L4 | PALCI | University of Pittsburgh | PALCI-OUT-51003 | PITT-51003 |

| L5 | PALCI | IDS | PALCI-OUT-60001 | IDS-70001 |

| L6 | IDS | SUNY Cobleskill | IDS-OUT-81001 | COB-81001 |

| L7 | IDS | SUNY Brockport | IDS-OUT-81002 | BRO-81002 |

| L8 | IDS | SUNY Geneseo | IDS-OUT-80001 | GENESEO-90001 |


PALCI correlates L1 with L2–L5; IDS correlates L5 with L6–L8. Each leg preserves its own identifiers. The header does not enumerate the rota.

## 2. Common path — six supplier reviews


### A.1 — The New School → PALCI (L1): Request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <request>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in Urban Design</title>
      <author>Jane Example</author>
      <bibliographicMatchInfo>
        <matchingAlgorithm>https://example.org/matching/title-author/v1</matchingAlgorithm>
        <matchKey>8f72ab91</matchKey>
      </bibliographicMatchInfo>
    </bibliographicInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
      <needBeforeDate>2027-01-15T17:00:00Z</needBeforeDate>
      <supplierReviewInterval>PT24H</supplierReviewInterval>
      <lateResponseHandling>Notify</lateResponseHandling>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyCode>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <alternateAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </alternateAgencyId>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>tns-ill@example.org</email>
    </requestingAgencyInfo>
    <billingInfo>
      <maximumCosts>
        <currencyCode>USD</currencyCode>
        <monetaryValue>25.00</monetaryValue>
      </maximumCosts>
    </billingInfo>
  </request>
</ISO18626Message>
```


### A.2 — PALCI → The New School (L1): RequestReceived

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-04T09:05:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-04T09:05:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.3 — PALCI → Temple University (L2): Request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <request>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TEMPLE</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-04T09:10:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51001</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in Urban Design</title>
      <author>Jane Example</author>
      <bibliographicMatchInfo>
        <matchingAlgorithm>https://example.org/matching/title-author/v1</matchingAlgorithm>
        <matchKey>8f72ab91</matchKey>
      </bibliographicMatchInfo>
    </bibliographicInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
      <needBeforeDate>2027-01-15T17:00:00Z</needBeforeDate>
      <supplierReviewInterval>PT24H</supplierReviewInterval>
      <lateResponseHandling>Notify</lateResponseHandling>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyCode>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <alternateAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </alternateAgencyId>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>tns-ill@example.org</email>
    </requestingAgencyInfo>
    <billingInfo>
      <maximumCosts>
        <currencyCode>USD</currencyCode>
        <monetaryValue>25.00</monetaryValue>
      </maximumCosts>
    </billingInfo>
  </request>
</ISO18626Message>
```


### A.4 — Temple University → PALCI (L2): RequestReceived

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TEMPLE</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-04T09:15:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>TEMPLE-51001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-04T09:15:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.5 — PALCI → The New School (L1): Temple under review.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-04T09:16:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Temple under review.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TEMPLE</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>Temple University</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>TEMPLE</agencyIdValue>
        </agencyId>
        <requestId>TEMPLE-51001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnderReview</reviewStatus>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.6 — Temple University → PALCI (L2): Temple cannot supply

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TEMPLE</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>TEMPLE-51001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <reasonUnfilled ill:scheme="https://example.org/outcomes">NotOnShelf</reasonUnfilled>
    </messageInfo>
    <statusInfo>
      <status>Unfilled</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.7 — PALCI → The New School (L1): Temple unable to supply.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-04T10:01:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Temple unable to supply.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TEMPLE</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>Temple University</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>TEMPLE</agencyIdValue>
        </agencyId>
        <requestId>TEMPLE-51001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnableToSupply</reviewStatus>
      <reviewReason ill:scheme="https://example.org/outcomes">NotOnShelf</reviewReason>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.8 — PALCI → Penn State (L3): Request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <request>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PENNSTATE</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-04T10:10:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51002</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in Urban Design</title>
      <author>Jane Example</author>
      <bibliographicMatchInfo>
        <matchingAlgorithm>https://example.org/matching/title-author/v1</matchingAlgorithm>
        <matchKey>8f72ab91</matchKey>
      </bibliographicMatchInfo>
    </bibliographicInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
      <needBeforeDate>2027-01-15T17:00:00Z</needBeforeDate>
      <supplierReviewInterval>PT24H</supplierReviewInterval>
      <lateResponseHandling>Notify</lateResponseHandling>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyCode>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <alternateAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </alternateAgencyId>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>tns-ill@example.org</email>
    </requestingAgencyInfo>
    <billingInfo>
      <maximumCosts>
        <currencyCode>USD</currencyCode>
        <monetaryValue>25.00</monetaryValue>
      </maximumCosts>
    </billingInfo>
  </request>
</ISO18626Message>
```


### A.9 — Penn State → PALCI (L3): RequestReceived

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PENNSTATE</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-04T10:15:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51002</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PENN-51002</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-04T10:15:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.10 — PALCI → The New School (L1): Penn State under review.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-04T10:16:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Penn State under review.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PENNSTATE</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>Penn State</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>PENNSTATE</agencyIdValue>
        </agencyId>
        <requestId>PENN-51002</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnderReview</reviewStatus>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.11 — PALCI → The New School (L1): Penn State review interval expired without commitment.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T10:11:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Penn State review interval expired without commitment.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PENNSTATE</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>Penn State</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>PENNSTATE</agencyIdValue>
        </agencyId>
        <requestId>PENN-51002</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>AgedOut</reviewStatus>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


> Penn State accepted the Request at 10:10 UTC on January 4 (timestampReceived in the initial confirmation). PT24H expires at 10:10 UTC on January 5. No substantive decision arrived before expiration. The opportunity is closed at AgedOut; no supplier-declared Unfilled or application error is inferred. A late decision is not a new opportunity.


### A.12 — PALCI → University of Pittsburgh (L4): Request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <request>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PITT</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T10:20:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51003</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in Urban Design</title>
      <author>Jane Example</author>
      <bibliographicMatchInfo>
        <matchingAlgorithm>https://example.org/matching/title-author/v1</matchingAlgorithm>
        <matchKey>8f72ab91</matchKey>
      </bibliographicMatchInfo>
    </bibliographicInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
      <needBeforeDate>2027-01-15T17:00:00Z</needBeforeDate>
      <supplierReviewInterval>PT24H</supplierReviewInterval>
      <lateResponseHandling>Notify</lateResponseHandling>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyCode>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <alternateAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </alternateAgencyId>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>tns-ill@example.org</email>
    </requestingAgencyInfo>
    <billingInfo>
      <maximumCosts>
        <currencyCode>USD</currencyCode>
        <monetaryValue>25.00</monetaryValue>
      </maximumCosts>
    </billingInfo>
  </request>
</ISO18626Message>
```


### A.13 — University of Pittsburgh → PALCI (L4): RequestReceived

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PITT</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T10:25:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51003</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PITT-51003</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-05T10:25:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.14 — PALCI → The New School (L1): Pittsburgh under review.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T10:26:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Pittsburgh under review.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PITT</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>University of Pittsburgh</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>PITT</agencyIdValue>
        </agencyId>
        <requestId>PITT-51003</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnderReview</reviewStatus>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.15 — University of Pittsburgh → PALCI (L4): Pittsburgh cannot supply

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PITT</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T12:00:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51003</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PITT-51003</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <reasonUnfilled ill:scheme="https://example.org/outcomes">NonCirculating</reasonUnfilled>
    </messageInfo>
    <statusInfo>
      <status>Unfilled</status>
      <lastChange>2027-01-05T12:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.16 — PALCI → The New School (L1): Pittsburgh unable to supply.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T12:01:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Pittsburgh unable to supply.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PITT</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>University of Pittsburgh</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>PITT</agencyIdValue>
        </agencyId>
        <requestId>PITT-51003</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnableToSupply</reviewStatus>
      <reviewReason ill:scheme="https://example.org/outcomes">NonCirculating</reviewReason>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.17 — PALCI → IDS (L5): Request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <request>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T12:10:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in Urban Design</title>
      <author>Jane Example</author>
      <bibliographicMatchInfo>
        <matchingAlgorithm>https://example.org/matching/title-author/v1</matchingAlgorithm>
        <matchKey>8f72ab91</matchKey>
      </bibliographicMatchInfo>
    </bibliographicInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
      <needBeforeDate>2027-01-15T17:00:00Z</needBeforeDate>
      <supplierReviewInterval>PT24H</supplierReviewInterval>
      <lateResponseHandling>Notify</lateResponseHandling>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyCode>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <alternateAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </alternateAgencyId>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>tns-ill@example.org</email>
    </requestingAgencyInfo>
    <billingInfo>
      <maximumCosts>
        <currencyCode>USD</currencyCode>
        <monetaryValue>25.00</monetaryValue>
      </maximumCosts>
    </billingInfo>
  </request>
</ISO18626Message>
```


### A.18 — IDS → PALCI (L5): RequestReceived

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T12:15:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-05T12:15:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.19 — IDS → SUNY Cobleskill (L6): Request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <request>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>COBLESKILL</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T12:20:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-81001</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in Urban Design</title>
      <author>Jane Example</author>
      <bibliographicMatchInfo>
        <matchingAlgorithm>https://example.org/matching/title-author/v1</matchingAlgorithm>
        <matchKey>8f72ab91</matchKey>
      </bibliographicMatchInfo>
    </bibliographicInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
      <needBeforeDate>2027-01-15T17:00:00Z</needBeforeDate>
      <supplierReviewInterval>PT24H</supplierReviewInterval>
      <lateResponseHandling>Notify</lateResponseHandling>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyCode>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <alternateAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </alternateAgencyId>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>tns-ill@example.org</email>
    </requestingAgencyInfo>
    <billingInfo>
      <maximumCosts>
        <currencyCode>USD</currencyCode>
        <monetaryValue>25.00</monetaryValue>
      </maximumCosts>
    </billingInfo>
  </request>
</ISO18626Message>
```


### A.20 — SUNY Cobleskill → IDS (L6): RequestReceived

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>COBLESKILL</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T12:25:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-81001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>COB-81001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-05T12:25:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.21 — IDS → PALCI (L5): SUNY Cobleskill under review.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T12:26:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>SUNY Cobleskill under review.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>COBLESKILL</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Cobleskill</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>COBLESKILL</agencyIdValue>
        </agencyId>
        <requestId>COB-81001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnderReview</reviewStatus>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.22 — PALCI → The New School (L1): SUNY Cobleskill under review.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T12:27:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>SUNY Cobleskill under review.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>COBLESKILL</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Cobleskill</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>COBLESKILL</agencyIdValue>
        </agencyId>
        <requestId>COB-81001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnderReview</reviewStatus>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.23 — SUNY Cobleskill → IDS (L6): Individual Unfilled

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>COBLESKILL</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T13:00:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-81001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>COB-81001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <reasonUnfilled ill:scheme="https://example.org/outcomes">NotOnShelf</reasonUnfilled>
    </messageInfo>
    <statusInfo>
      <status>Unfilled</status>
      <lastChange>2027-01-05T13:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.24 — IDS → PALCI (L5): SUNY Cobleskill unable to supply.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T13:01:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>SUNY Cobleskill unable to supply.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>COBLESKILL</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Cobleskill</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>COBLESKILL</agencyIdValue>
        </agencyId>
        <requestId>COB-81001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnableToSupply</reviewStatus>
      <reviewReason ill:scheme="https://example.org/outcomes">NotOnShelf</reviewReason>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.25 — PALCI → The New School (L1): SUNY Cobleskill unable to supply.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T13:02:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>SUNY Cobleskill unable to supply.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>COBLESKILL</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Cobleskill</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>COBLESKILL</agencyIdValue>
        </agencyId>
        <requestId>COB-81001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnableToSupply</reviewStatus>
      <reviewReason ill:scheme="https://example.org/outcomes">NotOnShelf</reviewReason>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.26 — IDS → SUNY Brockport (L7): Request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <request>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>BROCKPORT</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T13:05:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-81002</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in Urban Design</title>
      <author>Jane Example</author>
      <bibliographicMatchInfo>
        <matchingAlgorithm>https://example.org/matching/title-author/v1</matchingAlgorithm>
        <matchKey>8f72ab91</matchKey>
      </bibliographicMatchInfo>
    </bibliographicInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
      <needBeforeDate>2027-01-15T17:00:00Z</needBeforeDate>
      <supplierReviewInterval>PT24H</supplierReviewInterval>
      <lateResponseHandling>Notify</lateResponseHandling>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyCode>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <alternateAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </alternateAgencyId>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>tns-ill@example.org</email>
    </requestingAgencyInfo>
    <billingInfo>
      <maximumCosts>
        <currencyCode>USD</currencyCode>
        <monetaryValue>25.00</monetaryValue>
      </maximumCosts>
    </billingInfo>
  </request>
</ISO18626Message>
```


### A.27 — SUNY Brockport → IDS (L7): RequestReceived

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>BROCKPORT</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T13:10:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-81002</requestingAgencyRequestId>
      <supplyingAgencyRequestId>BRO-81002</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-05T13:10:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.28 — IDS → PALCI (L5): SUNY Brockport under review.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T13:11:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>SUNY Brockport under review.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>BROCKPORT</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Brockport</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>BROCKPORT</agencyIdValue>
        </agencyId>
        <requestId>BRO-81002</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnderReview</reviewStatus>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.29 — PALCI → The New School (L1): SUNY Brockport under review.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T13:12:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>SUNY Brockport under review.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>BROCKPORT</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Brockport</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>BROCKPORT</agencyIdValue>
        </agencyId>
        <requestId>BRO-81002</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnderReview</reviewStatus>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.30 — SUNY Brockport → IDS (L7): Individual Unfilled

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>BROCKPORT</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T14:00:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-81002</requestingAgencyRequestId>
      <supplyingAgencyRequestId>BRO-81002</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <reasonUnfilled ill:scheme="https://example.org/outcomes">CheckedOut</reasonUnfilled>
    </messageInfo>
    <statusInfo>
      <status>Unfilled</status>
      <lastChange>2027-01-05T14:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.31 — IDS → PALCI (L5): SUNY Brockport unable to supply.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:01:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>SUNY Brockport unable to supply.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>BROCKPORT</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Brockport</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>BROCKPORT</agencyIdValue>
        </agencyId>
        <requestId>BRO-81002</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnableToSupply</reviewStatus>
      <reviewReason ill:scheme="https://example.org/outcomes">CheckedOut</reviewReason>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.32 — PALCI → The New School (L1): SUNY Brockport unable to supply.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:02:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>SUNY Brockport unable to supply.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>BROCKPORT</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Brockport</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>BROCKPORT</agencyIdValue>
        </agencyId>
        <requestId>BRO-81002</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnableToSupply</reviewStatus>
      <reviewReason ill:scheme="https://example.org/outcomes">CheckedOut</reviewReason>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.33 — IDS → SUNY Geneseo (L8): Request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <request>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T14:05:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
    </header>
    <bibliographicInfo>
      <title>Studies in Urban Design</title>
      <author>Jane Example</author>
      <bibliographicMatchInfo>
        <matchingAlgorithm>https://example.org/matching/title-author/v1</matchingAlgorithm>
        <matchKey>8f72ab91</matchKey>
      </bibliographicMatchInfo>
    </bibliographicInfo>
    <serviceInfo>
      <serviceType>Loan</serviceType>
      <needBeforeDate>2027-01-15T17:00:00Z</needBeforeDate>
      <supplierReviewInterval>PT24H</supplierReviewInterval>
      <lateResponseHandling>Notify</lateResponseHandling>
    </serviceInfo>
    <supplierInfo>
      <sortOrder>1</sortOrder>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <bibliographicRecordId>
        <bibliographicRecordIdentifierCode ill:scheme="https://example.org/geneseo/record-types">Local</bibliographicRecordIdentifierCode>
        <bibliographicRecordIdentifier>GEN-LOCAL-123</bibliographicRecordIdentifier>
      </bibliographicRecordId>
      <callNumber>NA 100 E95</callNumber>
      <summaryHoldings>One circulating copy</summaryHoldings>
      <availabilityNote>Availability subject to shelf check</availabilityNote>
    </supplierInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyCode>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <alternateAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </alternateAgencyId>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>tns-ill@example.org</email>
    </requestingAgencyInfo>
    <billingInfo>
      <maximumCosts>
        <currencyCode>USD</currencyCode>
        <monetaryValue>25.00</monetaryValue>
      </maximumCosts>
    </billingInfo>
  </request>
</ISO18626Message>
```


### A.34 — SUNY Geneseo → IDS (L8): RequestReceived

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T14:10:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>GENESEO-90001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-05T14:10:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.35 — IDS → PALCI (L5): SUNY Geneseo under review.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:11:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>SUNY Geneseo under review.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnderReview</reviewStatus>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### A.36 — PALCI → The New School (L1): SUNY Geneseo under review.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:12:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>SUNY Geneseo under review.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnderReview</reviewStatus>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```



## 3. Common path — scoped communications

Scope designates the intended audience, not the entity being discussed. The New School asks Geneseo for a status update and sends a map-handling note. PALCI and IDS relay within their own protocol relationships. Redundant scope is omitted when the immediate protocol recipient is the intended audience.

StatusRequestResponse carries statusInfo for its own exchange. Intermediaries additionally relay the downstream status using reportedStatusInfo with the authoritative lastChange and requestReference. Scope is audience, not subject. General information uses Notification and note. Inquiry correlation remains a dependency of the error handling amendment.


### B.1 — The New School → PALCI (L1): StatusRequest for Geneseo

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:20:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <scope>
      <scopeType>Institution</scopeType>
      <agencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </agencyId>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </scope>
    <action>StatusRequest</action>
    <note>Please confirm whether the item is still being reviewed.</note>
  </requestingAgencyMessage>
</ISO18626Message>
```


### B.2 — PALCI → IDS (L5): StatusRequest for Geneseo

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:20:10Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <scope>
      <scopeType>Institution</scopeType>
      <agencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </agencyId>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </scope>
    <action>StatusRequest</action>
    <note>Please confirm whether the item is still being reviewed.</note>
  </requestingAgencyMessage>
</ISO18626Message>
```


### B.3 — IDS → SUNY Geneseo (L8): StatusRequest for Geneseo

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T14:20:20Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>GENESEO-90001</supplyingAgencyRequestId>
    </header>
    <action>StatusRequest</action>
    <note>Please confirm whether the item is still being reviewed.</note>
  </requestingAgencyMessage>
</ISO18626Message>
```


### B.4 — SUNY Geneseo → IDS (L8): Geneseo answers

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T14:21:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>GENESEO-90001</supplyingAgencyRequestId>
    </header>
    <scope>
      <scopeType>Institution</scopeType>
      <agencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </agencyId>
      <requestReference>
        <agencyId>
          <agencyIdType>ISIL</agencyIdType>
          <agencyIdValue>US-nnns</agencyIdValue>
        </agencyId>
        <requestId>TNS-ILL-10001</requestId>
        <requestIdRole>Requesting</requestIdRole>
      </requestReference>
    </scope>
    <messageInfo>
      <reasonForMessage>StatusRequestResponse</reasonForMessage>
      <note>Still under review; no commitment.</note>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-05T14:10:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### B.5 — IDS → PALCI (L5): IDS relays answer

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:21:10Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <scope>
      <scopeType>Institution</scopeType>
      <agencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </agencyId>
      <requestReference>
        <agencyId>
          <agencyIdType>ISIL</agencyIdType>
          <agencyIdValue>US-nnns</agencyIdValue>
        </agencyId>
        <requestId>TNS-ILL-10001</requestId>
        <requestIdRole>Requesting</requestIdRole>
      </requestReference>
    </scope>
    <messageInfo>
      <reasonForMessage>StatusRequestResponse</reasonForMessage>
      <note>Geneseo reports RequestReceived; still under review.</note>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-05T12:15:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <reportedStatusInfo>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <statusInfo>
        <status>RequestReceived</status>
        <lastChange>2027-01-05T14:10:00Z</lastChange>
      </statusInfo>
    </reportedStatusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### B.6 — PALCI → The New School (L1): PALCI relays answer

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:21:20Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusRequestResponse</reasonForMessage>
      <note>Geneseo reports RequestReceived; still under review. PALCI request remains active.</note>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-04T09:05:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <reportedStatusInfo>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <statusInfo>
        <status>RequestReceived</status>
        <lastChange>2027-01-05T14:10:00Z</lastChange>
      </statusInfo>
    </reportedStatusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### B.7 — The New School → PALCI (L1): General information for Geneseo

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:40:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <scope>
      <scopeType>Institution</scopeType>
      <agencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </agencyId>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </scope>
    <action>Notification</action>
    <note>Please verify that the accompanying maps are present before dispatch.</note>
  </requestingAgencyMessage>
</ISO18626Message>
```


### B.8 — PALCI → IDS (L5): General information for Geneseo

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:40:10Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <scope>
      <scopeType>Institution</scopeType>
      <agencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </agencyId>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </scope>
    <action>Notification</action>
    <note>Please verify that the accompanying maps are present before dispatch.</note>
  </requestingAgencyMessage>
</ISO18626Message>
```


### B.9 — IDS → SUNY Geneseo (L8): General information for Geneseo

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T14:40:20Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>GENESEO-90001</supplyingAgencyRequestId>
    </header>
    <action>Notification</action>
    <note>Please verify that the accompanying maps are present before dispatch.</note>
  </requestingAgencyMessage>
</ISO18626Message>
```


### B.10 — SUNY Geneseo → IDS (L8): General information for New School

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T14:45:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>GENESEO-90001</supplyingAgencyRequestId>
    </header>
    <scope>
      <scopeType>Institution</scopeType>
      <agencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </agencyId>
      <requestReference>
        <agencyId>
          <agencyIdType>ISIL</agencyIdType>
          <agencyIdValue>US-nnns</agencyIdValue>
        </agencyId>
        <requestId>TNS-ILL-10001</requestId>
        <requestIdRole>Requesting</requestIdRole>
      </requestReference>
    </scope>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Handling note received. Item and maps not yet verified.</note>
    </messageInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### B.11 — IDS → PALCI (L5): General information for New School

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:45:10Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <scope>
      <scopeType>Institution</scopeType>
      <agencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </agencyId>
      <requestReference>
        <agencyId>
          <agencyIdType>ISIL</agencyIdType>
          <agencyIdValue>US-nnns</agencyIdValue>
        </agencyId>
        <requestId>TNS-ILL-10001</requestId>
        <requestIdRole>Requesting</requestIdRole>
      </requestReference>
    </scope>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Handling note received. Item and maps not yet verified.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### B.12 — PALCI → The New School (L1): General information for New School

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:45:20Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Handling note received. Item and maps not yet verified.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```



## 4. Happy path — actual dispatch

This and section 5 are mutually exclusive continuations of section 3. Dispatch occurs 6 January at 10:15 UTC. IDS and PALCI report fulfillment only after actual downstream dispatch is established.


### H.1 — SUNY Geneseo → IDS (L8): Actual Loaned

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-06T10:15:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>GENESEO-90001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-01-15T10:15:00Z</dueDate>
      <lastChange>2027-01-06T10:15:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Library Lane</line1>
          <locality>Geneseo</locality>
          <postalCode>14454</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>geneseo-ill@example.org</email>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-06T10:15:00Z</dateSent>
      <itemId>GENESEO-PHYSICAL-001</itemId>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <returnInfo>
      <name>Illustrative SUNY return facility</name>
      <physicalAddress>
        <line1>300 Example Distribution Road</line1>
        <locality>Albany</locality>
        <postalCode>12201</postalCode>
        <region>NY</region>
        <country>US</country>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### H.2 — IDS → PALCI (L5): Actual Loaned

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-06T10:16:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-01-15T10:15:00Z</dueDate>
      <lastChange>2027-01-06T10:16:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Library Lane</line1>
          <locality>Geneseo</locality>
          <postalCode>14454</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>geneseo-ill@example.org</email>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-06T10:15:00Z</dateSent>
      <itemId>GENESEO-PHYSICAL-001</itemId>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <returnInfo>
      <name>Illustrative SUNY return facility</name>
      <physicalAddress>
        <line1>300 Example Distribution Road</line1>
        <locality>Albany</locality>
        <postalCode>12201</postalCode>
        <region>NY</region>
        <country>US</country>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### H.3 — PALCI → The New School (L1): Actual Loaned

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-06T10:17:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-01-15T10:15:00Z</dueDate>
      <lastChange>2027-01-06T10:17:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Library Lane</line1>
          <locality>Geneseo</locality>
          <postalCode>14454</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>geneseo-ill@example.org</email>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-06T10:15:00Z</dateSent>
      <itemId>GENESEO-PHYSICAL-001</itemId>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <returnInfo>
      <name>Illustrative SUNY return facility</name>
      <physicalAddress>
        <line1>300 Example Distribution Road</line1>
        <locality>Albany</locality>
        <postalCode>12201</postalCode>
        <region>NY</region>
        <country>US</country>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```



## 5. Unhappy path — IDS cannot fulfill

Alternative to section 4. Geneseo cannot supply. IDS has exhausted its eligible candidates. PALCI is assumed eventually to have no remaining eligible supplier or network; if it does, it continues selection instead of sending U.6.


### U.1 — SUNY Geneseo → IDS (L8): Geneseo declines

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-06T10:15:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>GENESEO-90001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <reasonUnfilled ill:scheme="https://example.org/outcomes">NotOnShelf</reasonUnfilled>
    </messageInfo>
    <statusInfo>
      <status>Unfilled</status>
      <lastChange>2027-01-06T10:15:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### U.2 — IDS → PALCI (L5): Individual supplier outcome

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-06T10:16:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Geneseo unable to supply.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnableToSupply</reviewStatus>
      <reviewReason ill:scheme="https://example.org/outcomes">NotOnShelf</reviewReason>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### U.3 — PALCI → The New School (L1): Individual supplier outcome relayed

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-06T10:17:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Geneseo unable to supply.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnableToSupply</reviewStatus>
      <reviewReason ill:scheme="https://example.org/outcomes">NotOnShelf</reviewReason>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### U.4 — IDS → PALCI (L5): IDS network Unfilled

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-06T10:20:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <note>Eligible IDS selection concluded.</note>
      <reasonUnfilled ill:scheme="https://example.org/outcomes">NoAvailableSupplier</reasonUnfilled>
    </messageInfo>
    <statusInfo>
      <status>Unfilled</status>
      <lastChange>2027-01-06T10:20:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### U.5 — PALCI → The New School (L1): IDS outcome reported; PALCI still active

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-06T10:21:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>IDS concluded without fulfillment; PALCI reviewing remaining eligible options.</note>
    </messageInfo>
    <supplierInfo>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnableToSupply</reviewStatus>
      <reviewReason ill:scheme="https://example.org/outcomes">NoAvailableSupplier</reviewReason>
    </supplierReviewInfo>
    <reportedStatusInfo>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <statusInfo>
        <status>Unfilled</status>
        <lastChange>2027-01-06T10:20:00Z</lastChange>
      </statusInfo>
    </reportedStatusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


### U.6 — PALCI → The New School (L1): PALCI own Unfilled

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-06T10:30:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <note>PALCI eligible supplier selection concluded.</note>
      <reasonUnfilled ill:scheme="https://example.org/outcomes">NoAvailableSupplier</reasonUnfilled>
    </messageInfo>
    <statusInfo>
      <status>Unfilled</status>
      <lastChange>2027-01-06T10:30:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

## 6. Review expiration, late response and need-before date

An initial successful RequestConfirmation anchors the review interval. Here Penn State received the Request at 10:10 UTC January 4. The candidate opportunity terminates at 10:10 UTC January 5 if no substantive response is received.

### T.1 — Penn State → PALCI: initial confirmation

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PENNSTATE</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:10:01Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51002</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:10:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>
```

### T.2 — Penn State → PALCI: late willingness to supply

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PENNSTATE</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T10:30:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51002</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PENN-51002</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T10:30:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### T.3 — PALCI → The New School: Notify, no reinstatement

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T10:31:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>Penn State responded after its review interval expired; opportunity remains closed.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PENNSTATE</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>Penn State</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>PENNSTATE</agencyIdValue>
        </agencyId>
        <requestId>PENN-51002</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>AgedOut</reviewStatus>
      <reviewReason>LateResponse</reviewReason>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### T.4 — PALCI → Penn State: notification of closed review

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PENNSTATE</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T10:31:10Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51002</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PENN-51002</supplyingAgencyRequestId>
    </header>
    <action>Notification</action>
    <note>The review opportunity expired; your late decision does not authorize fulfillment.</note>
  </requestingAgencyMessage>
</ISO18626Message>
```

The Reject alternative below is provisional: the exact error code and requester-side asynchronous grammar are to be finalized in the error handling sprint. No aggregate status is rewritten.

### T.5 — PALCI → Penn State: Reject alternative

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>PENNSTATE</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T10:31:10Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-51002</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PENN-51002</supplyingAgencyRequestId>
    </header>
    <action>Notification</action>
    <errorData>
      <errorType>ReviewExpired</errorType>
      <errorValue>Late review response cannot be applied.</errorValue>
    </errorData>
  </requestingAgencyMessage>
</ISO18626Message>
```


### Timing scenarios (informative)

| Case | Review reference and interval | Result |
|---|---|---|
| Timely response | Accepted Jan 4 10:10, PT24H; valid response received Jan 5 10:09 | Review satisfied. |
| Late response | Same; response received Jan 5 10:30 | AgedOut; Reject or Notify without reopening. |
| Request confirmation or RequestReceived only | Same; no substantive response before expiration | AgedOut. |
| Timely conditional proposal | Geneseo accepts Jan 5 14:05; PT24H; proposal received Jan 5 15:00 | Review satisfied; proposal timer governs. |
| Initial requester proposal | Proposal expires Jan 5 12:00; review expires Jan 5 10:10 | Review ages out first if no substantive response. If proposal expires first, conditional procedure governs. |
| Limited remaining time | Candidate accepts Jan 14 09:00; PT48H requested; needBeforeDate Jan 15 17:00 | Effective interval no longer than PT32H; broker may allocate less. |
| Unknown response/dispatch outcome | A timely response may have been lost | Do not infer a negative decision or erase actual fulfillment; reconcile before authorizing conflicting fulfillment. |

No additional mandatory acknowledgement is introduced. The examples assume the selecting agency records timely substantive responses, does not duplicate fulfillment, and preserves the request's need-before constraint.

## 7. Network-scoped inquiry and unavailable institution scope

### S.1 — TNS → PALCI: inquiry addressed to IDS network

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:25:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <scope>
      <scopeType>Network</scopeType>
      <agencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </agencyId>
    </scope>
    <action>StatusRequest</action>
    <note>Is IDS still evaluating this request?</note>
  </requestingAgencyMessage>
</ISO18626Message>
```

### S.2 — PALCI → IDS: audience reached

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:25:10Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <action>StatusRequest</action>
    <note>Is IDS still evaluating this request?</note>
  </requestingAgencyMessage>
</ISO18626Message>
```

### S.3 — IDS → PALCI: network status, member undisclosed

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:26:00Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <scope>
      <scopeType>Institution</scopeType>
      <agencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </agencyId>
      <requestReference>
        <agencyId>
          <agencyIdType>ISIL</agencyIdType>
          <agencyIdValue>US-nnns</agencyIdValue>
        </agencyId>
        <requestId>TNS-ILL-10001</requestId>
        <requestIdRole>Requesting</requestIdRole>
      </requestReference>
    </scope>
    <messageInfo>
      <reasonForMessage>StatusRequestResponse</reasonForMessage>
      <note>IDS is still evaluating eligible suppliers.</note>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-05T12:15:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### S.4 — PALCI → TNS: IDS reported network status

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:26:10Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusRequestResponse</reasonForMessage>
      <note>IDS reports RequestReceived; selection remains active.</note>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-04T09:05:00Z</lastChange>
    </statusInfo>
    <reportedStatusInfo>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <statusInfo>
        <status>RequestReceived</status>
        <lastChange>2027-01-05T12:15:00Z</lastChange>
      </statusInfo>
    </reportedStatusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

Alternative response to an explicit institution-scoped inquiry. Error data here is illustrative pending the error sprint; current local status remains authoritative.

### S.5 — PALCI → TNS: scope unavailable

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:27:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusRequestResponse</reasonForMessage>
      <errorData>
        <errorType>ScopeUnavailable</errorType>
        <errorValue>Network policy does not disclose member status.</errorValue>
      </errorData>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-04T09:05:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```


## 8. Conditional negotiation across networks

Alternative to unconditional happy path: after common review and general communications, Geneseo requires library-only use, no renewal and USD 30, exceeding the original USD 25 maximum. The initial RequestConfirmation anchor is January 5 14:05 UTC; Geneseo's proposal arrives before PT24H elapses. The conditional deadline is independent of that interval. The parties preserve the underlying negotiation prefix IDS-OUT-80001 and all terms/deadlines, while headers retain their own exchange identifiers. Actual supplier identification is disclosed for this negotiation. The brokers relay the decision; they do not agree independently. Time and costs are hypothetical.

### C.1 — Geneseo → IDS: identical proposed terms

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T15:00:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>GENESEO-90001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>ConditionsPending</status>
      <lastChange>2027-01-05T15:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Library Lane</line1>
          <locality>Geneseo</locality>
          <postalCode>14454</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>geneseo-ill@example.org</email>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <conditionInfo>
      <conditionSetId>IDS-OUT-80001-001</conditionSetId>
      <proposalExpiresAt>2027-01-07T17:00:00Z</proposalExpiresAt>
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
  </supplyingAgencyMessage>
</ISO18626Message>
```

### C.2 — IDS → PALCI: identical proposed terms

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T15:00:01Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>ConditionsPending</status>
      <lastChange>2027-01-05T15:00:01Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Library Lane</line1>
          <locality>Geneseo</locality>
          <postalCode>14454</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>geneseo-ill@example.org</email>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <conditionInfo>
      <conditionSetId>IDS-OUT-80001-001</conditionSetId>
      <proposalExpiresAt>2027-01-07T17:00:00Z</proposalExpiresAt>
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
  </supplyingAgencyMessage>
</ISO18626Message>
```

### C.3 — PALCI → TNS: identical proposed terms

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T15:00:02Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>ConditionsPending</status>
      <lastChange>2027-01-05T15:00:02Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Library Lane</line1>
          <locality>Geneseo</locality>
          <postalCode>14454</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>geneseo-ill@example.org</email>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <conditionInfo>
      <conditionSetId>IDS-OUT-80001-001</conditionSetId>
      <proposalExpiresAt>2027-01-07T17:00:00Z</proposalExpiresAt>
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
  </supplyingAgencyMessage>
</ISO18626Message>
```

### C.4 — TNS → PALCI: counterproposal preserves prefix

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T16:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <action>CounterProposal</action>
    <conditionInfo>
      <conditionSetId>IDS-OUT-80001-002</conditionSetId>
      <previousConditionSetId>IDS-OUT-80001-001</previousConditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <lendingConditions>
        <loanCondition>LibraryUseOnly</loanCondition>
        <loanCondition>NoRenewal</loanCondition>
      </lendingConditions>
      <financialConditions>
        <financialCondition>
          <costType>serviceFee</costType>
          <amount>
            <currencyCode>USD</currencyCode>
            <monetaryValue>25.00</monetaryValue>
          </amount>
        </financialCondition>
      </financialConditions>
    </conditionInfo>
  </requestingAgencyMessage>
</ISO18626Message>
```

### C.5 — PALCI → IDS: counterproposal preserves prefix

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T16:00:01Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <action>CounterProposal</action>
    <conditionInfo>
      <conditionSetId>IDS-OUT-80001-002</conditionSetId>
      <previousConditionSetId>IDS-OUT-80001-001</previousConditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <lendingConditions>
        <loanCondition>LibraryUseOnly</loanCondition>
        <loanCondition>NoRenewal</loanCondition>
      </lendingConditions>
      <financialConditions>
        <financialCondition>
          <costType>serviceFee</costType>
          <amount>
            <currencyCode>USD</currencyCode>
            <monetaryValue>25.00</monetaryValue>
          </amount>
        </financialCondition>
      </financialConditions>
    </conditionInfo>
  </requestingAgencyMessage>
</ISO18626Message>
```

### C.6 — IDS → Geneseo: counterproposal preserves prefix

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T16:00:02Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>GENESEO-90001</supplyingAgencyRequestId>
    </header>
    <action>CounterProposal</action>
    <conditionInfo>
      <conditionSetId>IDS-OUT-80001-002</conditionSetId>
      <previousConditionSetId>IDS-OUT-80001-001</previousConditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <lendingConditions>
        <loanCondition>LibraryUseOnly</loanCondition>
        <loanCondition>NoRenewal</loanCondition>
      </lendingConditions>
      <financialConditions>
        <financialCondition>
          <costType>serviceFee</costType>
          <amount>
            <currencyCode>USD</currencyCode>
            <monetaryValue>25.00</monetaryValue>
          </amount>
        </financialCondition>
      </financialConditions>
    </conditionInfo>
  </requestingAgencyMessage>
</ISO18626Message>
```

### C.7 — Geneseo → IDS: acceptance of exact counterproposal

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T17:00:00Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>GENESEO-90001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>ConditionsAccepted</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T17:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Library Lane</line1>
          <locality>Geneseo</locality>
          <postalCode>14454</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>geneseo-ill@example.org</email>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <conditionSetId>IDS-OUT-80001-002</conditionSetId>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### C.8 — IDS → PALCI: acceptance of exact counterproposal

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T17:00:01Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>ConditionsAccepted</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T17:00:01Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Library Lane</line1>
          <locality>Geneseo</locality>
          <postalCode>14454</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>geneseo-ill@example.org</email>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <conditionSetId>IDS-OUT-80001-002</conditionSetId>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### C.9 — PALCI → TNS: acceptance of exact counterproposal

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T17:00:02Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>ConditionsAccepted</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T17:00:02Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Library Lane</line1>
          <locality>Geneseo</locality>
          <postalCode>14454</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>geneseo-ill@example.org</email>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <conditionSetId>IDS-OUT-80001-002</conditionSetId>
  </supplyingAgencyMessage>
</ISO18626Message>
```

The acceptance branch assumes each network establishes its own WillSupply commitment once Geneseo accepts; candidate review alone never asserts this commitment. The alternative direct requester acceptance of the original offer is shown below (mutually exclusive, not after the counterproposal).

### C.10 — TNS → PALCI: direct acceptance alternative

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T16:30:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <action>AcceptConditions</action>
    <conditionSetId>IDS-OUT-80001-001</conditionSetId>
  </requestingAgencyMessage>
</ISO18626Message>
```

### C.11 — PALCI → IDS: direct acceptance alternative

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T16:30:01Z</timestamp>
      <requestingAgencyRequestId>PALCI-OUT-60001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>IDS-70001</supplyingAgencyRequestId>
    </header>
    <action>AcceptConditions</action>
    <conditionSetId>IDS-OUT-80001-001</conditionSetId>
  </requestingAgencyMessage>
</ISO18626Message>
```

### C.12 — IDS → Geneseo: direct acceptance alternative

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </requestingAgencyId>
      <supplyingNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplyingNetworkId>
      <timestamp>2027-01-05T16:30:02Z</timestamp>
      <requestingAgencyRequestId>IDS-OUT-80001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>GENESEO-90001</supplyingAgencyRequestId>
    </header>
    <action>AcceptConditions</action>
    <conditionSetId>IDS-OUT-80001-001</conditionSetId>
  </requestingAgencyMessage>
</ISO18626Message>
```

In either branch actual fulfillment follows H.1–H.3 once the agreement and all prerequisites are established. Financial assessment/settlement remains a separate workflow. Expiry of the original proposal after it has been accepted or superseded cannot cancel the agreement or revive the old set.

## 9. Configurable transparency

These are alternative disclosure choices for the same aggregate transaction. Opaque selection omits the optional individual review and downstream status notifications; it does not omit actual supplier identification at fulfillment. Partial disclosure communicates review events without reported downstream status.

Opaque example: ordinary inquiry to PALCI itself, not an institution-scoped query.

### V.1 — PALCI → TNS: own status only

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:21:20Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusRequestResponse</reasonForMessage>
      <note>Request received; network selection continues.</note>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-04T09:05:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### V.2 — PALCI → TNS: partially transparent review disclosure only

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:12:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
      <note>SUNY Geneseo under review.</note>
    </messageInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <supplierReviewInfo>
      <reviewStatus>UnderReview</reviewStatus>
    </supplierReviewInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### V.3 — PALCI → TNS: mandatory fulfilling identity, no optional review/status report

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-06T10:17:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-01-15T10:15:00Z</dueDate>
      <lastChange>2027-01-06T10:17:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Library Lane</line1>
          <locality>Geneseo</locality>
          <postalCode>14454</postalCode>
          <region>NY</region>
          <country>US</country>
        </physicalAddress>
      </address>
      <email>geneseo-ill@example.org</email>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-06T10:15:00Z</dateSent>
      <itemId>GENESEO-PHYSICAL-001</itemId>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <returnInfo>
      <name>Illustrative SUNY return facility</name>
      <physicalAddress>
        <line1>300 Example Distribution Road</line1>
        <locality>Albany</locality>
        <postalCode>12201</postalCode>
        <region>NY</region>
        <country>US</country>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

### V.4 — PALCI → TNS: distinct downstream and aggregate status

Alternative to B.6 (not part of the conditional path). Geneseo has reported WillSupply on its own exchange; PALCI remains RequestReceived. The reported lastChange belongs to Geneseo.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626" xmlns:ill="http://illtransactions.org/2013/iso18626" ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <requestingNetworkId>
        <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>PALCI</agencyIdValue>
      </requestingNetworkId>
      <timestamp>2027-01-05T14:22:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusRequestResponse</reasonForMessage>
      <note>Geneseo reports WillSupply; PALCI has not established an aggregate commitment.</note>
    </messageInfo>
    <statusInfo>
      <status>RequestReceived</status>
      <lastChange>2027-01-04T09:05:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
        <agencyIdValue>GENESEO</agencyIdValue>
      </supplierCode>
      <supplierNetworkId>
        <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
        <agencyIdValue>IDS</agencyIdValue>
      </supplierNetworkId>
      <supplierDescription>SUNY Geneseo</supplierDescription>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
          <agencyIdValue>IDS</agencyIdValue>
        </agencyId>
        <requestId>IDS-70001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
    </supplierInfo>
    <reportedStatusInfo>
      <requestReference>
        <agencyId>
          <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
          <agencyIdValue>GENESEO</agencyIdValue>
        </agencyId>
        <requestId>GENESEO-90001</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <statusInfo>
        <status>WillSupply</status>
        <lastChange>2027-01-05T14:21:00Z</lastChange>
      </statusInfo>
    </reportedStatusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

## 10. Verification and review limits

83 complete XML envelopes are well-formed; header identifier pairs match the transaction map. All 83 baseline-only projections validate against the shipping/tracking XSD after removing candidate elements (including the provisional asynchronous error payloads). These are proposed XML examples, not broker-XSD-valid messages. Provisional asynchronous error examples (ScopeUnavailable, ReviewExpired) depend on the forthcoming error amendment. No live network traffic or conformance test was performed. The existing cumulative shipping/tracking XSD is unchanged.

