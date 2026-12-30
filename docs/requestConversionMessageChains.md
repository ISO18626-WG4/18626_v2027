# Request conversion — complete message chains

**ISO 18626:2027 — working draft, 30 December 2026. Informative examples for committee review.**

Companion: [requestConversion.md](requestConversion.md). Each XML block is an independent message. All examples use proposed 2027 namespace and candidate schema. All bibliographic data, addresses, credentials, identifiers and endpoints are illustrative. Institutions are used for illustration only; no actual vendor or institutional capability is assumed. Each positive confirmation acknowledges processing of its corresponding message, not fulfillment or acceptance of a condition. The protocol-wide error confirmation contract remains open. Copy authorization and electronic lending permissions are independently established.

Each conditional/retry chain is an independent alternative. Local automation or circulation operations are described in prose rather than fabricated ISO messages. The examples use UTC; dates have been chosen to illustrate the workflow rather than actual service commitments.

## 1. Copy to physical Loan

A copy record may not support circulation or returns.

### 1A. Conditional negotiation — preserve identifiers

Both agencies can manage the effective service within the original ISO transaction.

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <messageId>TNS-RC-1C-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <pagesRequested>1-400</pagesRequested>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Copy</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-1C-002</messageId>
      <inReplyTo>TNS-RC-1C-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: ConditionsPending (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20150</supplyingAgencyRequestId>
      <messageId>NYU-RC-1C-003</messageId>
      <inReplyTo>TNS-RC-1C-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>ConditionsPending</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <conditionInfo>
      <conditionSetId>NNNS-10150-C1</conditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <itemFormat>Printed</itemFormat>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
    </conditionInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-1C-004</messageId>
      <inReplyTo>NYU-RC-1C-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: AcceptConditions**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20150</supplyingAgencyRequestId>
      <messageId>TNS-RC-1C-005</messageId>
      <inReplyTo>NYU-RC-1C-003</inReplyTo>
    </header>
    <action>AcceptConditions</action>
    <conditionSetId>NNNS-10150-C1</conditionSetId>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-1C-006</messageId>
      <inReplyTo>TNS-RC-1C-005</inReplyTo>
    </confirmationHeader>
    <action>AcceptConditions</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: WillSupply (StatusChange)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20150</supplyingAgencyRequestId>
      <messageId>NYU-RC-1C-007</messageId>
      <inReplyTo>TNS-RC-1C-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-1C-008</messageId>
      <inReplyTo>NYU-RC-1C-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Loaned (StatusChange)**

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
      <timestamp>2027-01-10T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20150</supplyingAgencyRequestId>
      <messageId>NYU-RC-1C-009</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <lastChange>2027-01-10T10:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>NYU Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-supplier@example.org</email>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-10T10:00:00Z</dateSent>
      <itemId>EXAMPLE-ITEM-1C</itemId>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-OUT-1C</trackingId>
    </shippingInfo>
    <returnInfo>
      <returnAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </returnAgencyId>
      <name>NYU Libraries</name>
      <physicalAddress>
        <line1>200 Example Avenue</line1>
        <locality>New York</locality>
        <postalCode>10001</postalCode>
        <region>NY</region>
        <country>US</country>
        <name>NYU Libraries</name>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-10T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <timestampReceived>2027-01-10T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-1C-010</messageId>
      <inReplyTo>NYU-RC-1C-009</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Received**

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
      <timestamp>2027-01-13T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20150</supplyingAgencyRequestId>
      <messageId>TNS-RC-1C-011</messageId>
    </header>
    <action>Received</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-1C</itemId>
    </itemRefs>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-13T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <timestampReceived>2027-01-13T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-1C-012</messageId>
      <inReplyTo>TNS-RC-1C-011</inReplyTo>
    </confirmationHeader>
    <action>Received</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

Local event: create or associate the circulation item using the actual supplied resource (e.g., NCIP AcceptItem); manage patron checkout against the effective Loan.

**TNS → NYU: ShippedReturn**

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
      <timestamp>2027-04-25T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20150</supplyingAgencyRequestId>
      <messageId>TNS-RC-1C-013</messageId>
    </header>
    <action>ShippedReturn</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-1C</itemId>
    </itemRefs>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-RETURN-1C</trackingId>
    </shippingInfo>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-25T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <timestampReceived>2027-04-25T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-1C-014</messageId>
      <inReplyTo>TNS-RC-1C-013</inReplyTo>
    </confirmationHeader>
    <action>ShippedReturn</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: LoanCompleted (StatusChange)**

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
      <timestamp>2027-04-28T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20150</supplyingAgencyRequestId>
      <messageId>NYU-RC-1C-015</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-04-28T10:00:00Z</lastChange>
    </statusInfo>
    <returnedItems>
      <itemId>EXAMPLE-ITEM-1C</itemId>
    </returnedItems>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-28T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10150</requestingAgencyRequestId>
      <timestampReceived>2027-04-28T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-1C-016</messageId>
      <inReplyTo>NYU-RC-1C-015</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

### 1B. Retry — establish a replacement transaction

At least one agency cannot manage the in-place conversion, but can process a new Request of the effective type. The original Request remains intact.

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10152</requestingAgencyRequestId>
      <messageId>TNS-RC-1R-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <pagesRequested>1-400</pagesRequested>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Copy</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10152</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-1R-002</messageId>
      <inReplyTo>TNS-RC-1R-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryPossible (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10152</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20152</supplyingAgencyRequestId>
      <messageId>NYU-RC-1R-003</messageId>
      <inReplyTo>TNS-RC-1R-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryPossible</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <retryInfo>
      <edition>3</edition>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
      <retryBefore>2027-01-08T17:00:00Z</retryBefore>
      <retryAfter>2027-01-04T09:00:00Z</retryAfter>
    </retryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10152</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-1R-004</messageId>
      <inReplyTo>NYU-RC-1R-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Retry Request**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <messageId>TNS-RC-1R-005</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>Retry</requestType>
      <requestingAgencyPreviousRequestId>NNNS-10152</requestingAgencyPreviousRequestId>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
    <conditionInfo>
      <conditionSetId>NNNS-10153-C1</conditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <itemFormat>Printed</itemFormat>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
    </conditionInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-1R-006</messageId>
      <inReplyTo>TNS-RC-1R-005</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryAccepted (StatusChange)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10152</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20152</supplyingAgencyRequestId>
      <messageId>NYU-RC-1R-007</messageId>
      <inReplyTo>TNS-RC-1R-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryAccepted</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10152</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-1R-008</messageId>
      <inReplyTo>NYU-RC-1R-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: WillSupply (ConditionsAccepted)**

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
      <timestamp>2027-01-05T11:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20153</supplyingAgencyRequestId>
      <messageId>NYU-RC-1R-009</messageId>
      <inReplyTo>TNS-RC-1R-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>ConditionsAccepted</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T11:00:00Z</lastChange>
    </statusInfo>
    <conditionSetId>NNNS-10153-C1</conditionSetId>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T11:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T11:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-1R-010</messageId>
      <inReplyTo>NYU-RC-1R-009</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>ConditionsAccepted</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Loaned (StatusChange)**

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
      <timestamp>2027-01-10T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20153</supplyingAgencyRequestId>
      <messageId>NYU-RC-1R-011</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <lastChange>2027-01-10T10:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>NYU Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-supplier@example.org</email>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-10T10:00:00Z</dateSent>
      <itemId>EXAMPLE-ITEM-1R</itemId>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-OUT-1R</trackingId>
    </shippingInfo>
    <returnInfo>
      <returnAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </returnAgencyId>
      <name>NYU Libraries</name>
      <physicalAddress>
        <line1>200 Example Avenue</line1>
        <locality>New York</locality>
        <postalCode>10001</postalCode>
        <region>NY</region>
        <country>US</country>
        <name>NYU Libraries</name>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-10T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <timestampReceived>2027-01-10T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-1R-012</messageId>
      <inReplyTo>NYU-RC-1R-011</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Received**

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
      <timestamp>2027-01-13T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20153</supplyingAgencyRequestId>
      <messageId>TNS-RC-1R-013</messageId>
    </header>
    <action>Received</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-1R</itemId>
    </itemRefs>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-13T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <timestampReceived>2027-01-13T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-1R-014</messageId>
      <inReplyTo>TNS-RC-1R-013</inReplyTo>
    </confirmationHeader>
    <action>Received</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

Local event: create or associate the circulation item using the actual supplied resource (e.g., NCIP AcceptItem); manage patron checkout against the effective Loan.

**TNS → NYU: ShippedReturn**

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
      <timestamp>2027-04-25T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20153</supplyingAgencyRequestId>
      <messageId>TNS-RC-1R-015</messageId>
    </header>
    <action>ShippedReturn</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-1R</itemId>
    </itemRefs>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-RETURN-1R</trackingId>
    </shippingInfo>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-25T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <timestampReceived>2027-04-25T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-1R-016</messageId>
      <inReplyTo>TNS-RC-1R-015</inReplyTo>
    </confirmationHeader>
    <action>ShippedReturn</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: LoanCompleted (StatusChange)**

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
      <timestamp>2027-04-28T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20153</supplyingAgencyRequestId>
      <messageId>NYU-RC-1R-017</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-04-28T10:00:00Z</lastChange>
    </statusInfo>
    <returnedItems>
      <itemId>EXAMPLE-ITEM-1R</itemId>
    </returnedItems>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-28T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10153</requestingAgencyRequestId>
      <timestampReceived>2027-04-28T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-1R-018</messageId>
      <inReplyTo>NYU-RC-1R-017</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

## 2. Physical Loan to Copy

A loan record may not support document delivery or copy completion. Copying authorization is assumed independently established.

### 2A. Conditional negotiation — preserve identifiers

Both agencies can manage the effective service within the original ISO transaction.

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10160</requestingAgencyRequestId>
      <messageId>TNS-RC-2C-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10160</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-2C-002</messageId>
      <inReplyTo>TNS-RC-2C-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: ConditionsPending (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10160</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20160</supplyingAgencyRequestId>
      <messageId>NYU-RC-2C-003</messageId>
      <inReplyTo>TNS-RC-2C-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>ConditionsPending</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <conditionInfo>
      <conditionSetId>NNNS-10160-C1</conditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <serviceType>Copy</serviceType>
      <publicationType>Book</publicationType>
      <itemFormat>PDF</itemFormat>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <titleOfComponent>Chapter 4</titleOfComponent>
        <pagesRequested>85-110</pagesRequested>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
    </conditionInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10160</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-2C-004</messageId>
      <inReplyTo>NYU-RC-2C-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: AcceptConditions**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10160</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20160</supplyingAgencyRequestId>
      <messageId>TNS-RC-2C-005</messageId>
      <inReplyTo>NYU-RC-2C-003</inReplyTo>
    </header>
    <action>AcceptConditions</action>
    <conditionSetId>NNNS-10160-C1</conditionSetId>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10160</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-2C-006</messageId>
      <inReplyTo>TNS-RC-2C-005</inReplyTo>
    </confirmationHeader>
    <action>AcceptConditions</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: WillSupply (StatusChange)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10160</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20160</supplyingAgencyRequestId>
      <messageId>NYU-RC-2C-007</messageId>
      <inReplyTo>TNS-RC-2C-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10160</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-2C-008</messageId>
      <inReplyTo>NYU-RC-2C-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: CopyCompleted (StatusChange)**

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
      <timestamp>2027-01-10T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10160</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20160</supplyingAgencyRequestId>
      <messageId>NYU-RC-2C-009</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>CopyCompleted</status>
      <lastChange>2027-01-10T10:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>NYU Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-supplier@example.org</email>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-10T10:00:00Z</dateSent>
      <URL>https://example.org/copy/2C.pdf</URL>
      <itemFormat>PDF</itemFormat>
      <serviceType>Copy</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-10T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10160</requestingAgencyRequestId>
      <timestampReceived>2027-01-10T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-2C-010</messageId>
      <inReplyTo>NYU-RC-2C-009</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

Local event: document delivery to the patron; no return is due.

### 2B. Retry — establish a replacement transaction

At least one agency cannot manage the in-place conversion, but can process a new Request of the effective type. The original Request remains intact.

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10162</requestingAgencyRequestId>
      <messageId>TNS-RC-2R-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10162</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-2R-002</messageId>
      <inReplyTo>TNS-RC-2R-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryPossible (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10162</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20162</supplyingAgencyRequestId>
      <messageId>NYU-RC-2R-003</messageId>
      <inReplyTo>TNS-RC-2R-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryPossible</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <retryInfo>
      <edition>3</edition>
      <itemFormat>PDF</itemFormat>
      <serviceType>Copy</serviceType>
      <publicationType>Book</publicationType>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <titleOfComponent>Chapter 4</titleOfComponent>
        <pagesRequested>85-110</pagesRequested>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <retryBefore>2027-01-08T17:00:00Z</retryBefore>
      <retryAfter>2027-01-04T09:00:00Z</retryAfter>
    </retryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10162</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-2R-004</messageId>
      <inReplyTo>NYU-RC-2R-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Retry Request**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10163</requestingAgencyRequestId>
      <messageId>TNS-RC-2R-005</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <titleOfComponent>Chapter 4</titleOfComponent>
      <pagesRequested>85-110</pagesRequested>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>Retry</requestType>
      <requestingAgencyPreviousRequestId>NNNS-10162</requestingAgencyPreviousRequestId>
      <serviceType>Copy</serviceType>
      <itemFormat>PDF</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10163</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-2R-006</messageId>
      <inReplyTo>TNS-RC-2R-005</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryAccepted (StatusChange)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10162</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20162</supplyingAgencyRequestId>
      <messageId>NYU-RC-2R-007</messageId>
      <inReplyTo>TNS-RC-2R-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryAccepted</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10162</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-2R-008</messageId>
      <inReplyTo>NYU-RC-2R-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: WillSupply (RequestResponse)**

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
      <timestamp>2027-01-05T11:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10163</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20163</supplyingAgencyRequestId>
      <messageId>NYU-RC-2R-009</messageId>
      <inReplyTo>TNS-RC-2R-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T11:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T11:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10163</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T11:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-2R-010</messageId>
      <inReplyTo>NYU-RC-2R-009</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: CopyCompleted (StatusChange)**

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
      <timestamp>2027-01-10T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10163</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20163</supplyingAgencyRequestId>
      <messageId>NYU-RC-2R-011</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>CopyCompleted</status>
      <lastChange>2027-01-10T10:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>NYU Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-supplier@example.org</email>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-10T10:00:00Z</dateSent>
      <URL>https://example.org/copy/2R.pdf</URL>
      <itemFormat>PDF</itemFormat>
      <serviceType>Copy</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-10T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10163</requestingAgencyRequestId>
      <timestampReceived>2027-01-10T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-2R-012</messageId>
      <inReplyTo>NYU-RC-2R-011</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

Local event: document delivery to the patron; no return is due.

## 3. Print Loan to Ebook Loan

A physical workflow may not manage a license or expiry.

### 3A. Conditional negotiation — preserve identifiers

Both agencies can manage the effective service within the original ISO transaction.

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <messageId>TNS-RC-3C-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-3C-002</messageId>
      <inReplyTo>TNS-RC-3C-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: ConditionsPending (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20170</supplyingAgencyRequestId>
      <messageId>NYU-RC-3C-003</messageId>
      <inReplyTo>TNS-RC-3C-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>ConditionsPending</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <conditionInfo>
      <conditionSetId>NNNS-10170-C1</conditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <serviceType>Loan</serviceType>
      <publicationType>EBook</publicationType>
      <itemFormat>EPUB</itemFormat>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000026</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-02-01T17:00:00Z</dueDate>
    </conditionInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-3C-004</messageId>
      <inReplyTo>NYU-RC-3C-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: AcceptConditions**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20170</supplyingAgencyRequestId>
      <messageId>TNS-RC-3C-005</messageId>
      <inReplyTo>NYU-RC-3C-003</inReplyTo>
    </header>
    <action>AcceptConditions</action>
    <conditionSetId>NNNS-10170-C1</conditionSetId>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-3C-006</messageId>
      <inReplyTo>TNS-RC-3C-005</inReplyTo>
    </confirmationHeader>
    <action>AcceptConditions</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: WillSupply (StatusChange)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20170</supplyingAgencyRequestId>
      <messageId>NYU-RC-3C-007</messageId>
      <inReplyTo>TNS-RC-3C-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-3C-008</messageId>
      <inReplyTo>NYU-RC-3C-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Loaned (StatusChange)**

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
      <timestamp>2027-01-10T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20170</supplyingAgencyRequestId>
      <messageId>NYU-RC-3C-009</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-02-01T17:00:00Z</dueDate>
      <lastChange>2027-01-10T10:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>NYU Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-supplier@example.org</email>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-10T10:00:00Z</dateSent>
      <URL>https://example.org/license/3C.lcpl</URL>
      <accessInfo>
        <patronId>opaque-example-3C</patronId>
        <accessCredential>EXAMPLE-ONLY</accessCredential>
        <printingLimit>20</printingLimit>
        <copyingLimit>2000</copyingLimit>
      </accessInfo>
      <itemFormat>EPUB</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-10T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <timestampReceived>2027-01-10T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-3C-010</messageId>
      <inReplyTo>NYU-RC-3C-009</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

Local event: requesting agency delivers access to the patron. The supplier’s license expires at the communicated due date; no physical return is implied.

**NYU → TNS: LoanCompleted (StatusChange)**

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
      <timestamp>2027-02-01T18:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20170</supplyingAgencyRequestId>
      <messageId>NYU-RC-3C-011</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-02-01T18:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-02-01T18:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10170</requestingAgencyRequestId>
      <timestampReceived>2027-02-01T18:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-3C-012</messageId>
      <inReplyTo>NYU-RC-3C-011</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

### 3B. Retry — establish a replacement transaction

At least one agency cannot manage the in-place conversion, but can process a new Request of the effective type. The original Request remains intact.

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10172</requestingAgencyRequestId>
      <messageId>TNS-RC-3R-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10172</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-3R-002</messageId>
      <inReplyTo>TNS-RC-3R-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryPossible (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10172</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20172</supplyingAgencyRequestId>
      <messageId>NYU-RC-3R-003</messageId>
      <inReplyTo>TNS-RC-3R-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryPossible</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <retryInfo>
      <edition>3</edition>
      <itemFormat>EPUB</itemFormat>
      <serviceType>Loan</serviceType>
      <publicationType>EBook</publicationType>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000026</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-02-01T17:00:00Z</dueDate>
      <retryBefore>2027-01-08T17:00:00Z</retryBefore>
      <retryAfter>2027-01-04T09:00:00Z</retryAfter>
    </retryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10172</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-3R-004</messageId>
      <inReplyTo>NYU-RC-3R-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Retry Request**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10173</requestingAgencyRequestId>
      <messageId>TNS-RC-3R-005</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000026</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>EBook</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>Retry</requestType>
      <requestingAgencyPreviousRequestId>NNNS-10172</requestingAgencyPreviousRequestId>
      <serviceType>Loan</serviceType>
      <itemFormat>EPUB</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
    <conditionInfo>
      <conditionSetId>NNNS-10173-C1</conditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <serviceType>Loan</serviceType>
      <publicationType>EBook</publicationType>
      <itemFormat>EPUB</itemFormat>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000026</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-02-01T17:00:00Z</dueDate>
    </conditionInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10173</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-3R-006</messageId>
      <inReplyTo>TNS-RC-3R-005</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryAccepted (StatusChange)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10172</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20172</supplyingAgencyRequestId>
      <messageId>NYU-RC-3R-007</messageId>
      <inReplyTo>TNS-RC-3R-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryAccepted</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10172</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-3R-008</messageId>
      <inReplyTo>NYU-RC-3R-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: WillSupply (ConditionsAccepted)**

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
      <timestamp>2027-01-05T11:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10173</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20173</supplyingAgencyRequestId>
      <messageId>NYU-RC-3R-009</messageId>
      <inReplyTo>TNS-RC-3R-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>ConditionsAccepted</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T11:00:00Z</lastChange>
    </statusInfo>
    <conditionSetId>NNNS-10173-C1</conditionSetId>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T11:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10173</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T11:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-3R-010</messageId>
      <inReplyTo>NYU-RC-3R-009</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>ConditionsAccepted</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Loaned (StatusChange)**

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
      <timestamp>2027-01-10T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10173</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20173</supplyingAgencyRequestId>
      <messageId>NYU-RC-3R-011</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-02-01T17:00:00Z</dueDate>
      <lastChange>2027-01-10T10:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>NYU Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-supplier@example.org</email>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-10T10:00:00Z</dateSent>
      <URL>https://example.org/license/3R.lcpl</URL>
      <accessInfo>
        <patronId>opaque-example-3R</patronId>
        <accessCredential>EXAMPLE-ONLY</accessCredential>
        <printingLimit>20</printingLimit>
        <copyingLimit>2000</copyingLimit>
      </accessInfo>
      <itemFormat>EPUB</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-10T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10173</requestingAgencyRequestId>
      <timestampReceived>2027-01-10T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-3R-012</messageId>
      <inReplyTo>NYU-RC-3R-011</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

Local event: requesting agency delivers access to the patron. The supplier’s license expires at the communicated due date; no physical return is implied.

**NYU → TNS: LoanCompleted (StatusChange)**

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
      <timestamp>2027-02-01T18:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10173</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20173</supplyingAgencyRequestId>
      <messageId>NYU-RC-3R-013</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-02-01T18:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-02-01T18:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10173</requestingAgencyRequestId>
      <timestampReceived>2027-02-01T18:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-3R-014</messageId>
      <inReplyTo>NYU-RC-3R-013</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

## 4. Ebook Loan to print Loan

An electronic workflow may not manage physical shipment or circulation.

### 4A. Conditional negotiation — preserve identifiers

Both agencies can manage the effective service within the original ISO transaction.

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <messageId>TNS-RC-4C-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000026</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>EBook</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Loan</serviceType>
      <itemFormat>EPUB</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-4C-002</messageId>
      <inReplyTo>TNS-RC-4C-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: ConditionsPending (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20180</supplyingAgencyRequestId>
      <messageId>NYU-RC-4C-003</messageId>
      <inReplyTo>TNS-RC-4C-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>ConditionsPending</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <conditionInfo>
      <conditionSetId>NNNS-10180-C1</conditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <itemFormat>Printed</itemFormat>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
    </conditionInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-4C-004</messageId>
      <inReplyTo>NYU-RC-4C-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: AcceptConditions**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20180</supplyingAgencyRequestId>
      <messageId>TNS-RC-4C-005</messageId>
      <inReplyTo>NYU-RC-4C-003</inReplyTo>
    </header>
    <action>AcceptConditions</action>
    <conditionSetId>NNNS-10180-C1</conditionSetId>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-4C-006</messageId>
      <inReplyTo>TNS-RC-4C-005</inReplyTo>
    </confirmationHeader>
    <action>AcceptConditions</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: WillSupply (StatusChange)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20180</supplyingAgencyRequestId>
      <messageId>NYU-RC-4C-007</messageId>
      <inReplyTo>TNS-RC-4C-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-4C-008</messageId>
      <inReplyTo>NYU-RC-4C-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Loaned (StatusChange)**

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
      <timestamp>2027-01-10T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20180</supplyingAgencyRequestId>
      <messageId>NYU-RC-4C-009</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <lastChange>2027-01-10T10:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>NYU Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-supplier@example.org</email>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-10T10:00:00Z</dateSent>
      <itemId>EXAMPLE-ITEM-4C</itemId>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-OUT-4C</trackingId>
    </shippingInfo>
    <returnInfo>
      <returnAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </returnAgencyId>
      <name>NYU Libraries</name>
      <physicalAddress>
        <line1>200 Example Avenue</line1>
        <locality>New York</locality>
        <postalCode>10001</postalCode>
        <region>NY</region>
        <country>US</country>
        <name>NYU Libraries</name>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-10T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <timestampReceived>2027-01-10T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-4C-010</messageId>
      <inReplyTo>NYU-RC-4C-009</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Received**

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
      <timestamp>2027-01-13T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20180</supplyingAgencyRequestId>
      <messageId>TNS-RC-4C-011</messageId>
    </header>
    <action>Received</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-4C</itemId>
    </itemRefs>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-13T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <timestampReceived>2027-01-13T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-4C-012</messageId>
      <inReplyTo>TNS-RC-4C-011</inReplyTo>
    </confirmationHeader>
    <action>Received</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

Local event: create or associate the circulation item using the actual supplied resource (e.g., NCIP AcceptItem); manage patron checkout against the effective Loan.

**TNS → NYU: ShippedReturn**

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
      <timestamp>2027-04-25T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20180</supplyingAgencyRequestId>
      <messageId>TNS-RC-4C-013</messageId>
    </header>
    <action>ShippedReturn</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-4C</itemId>
    </itemRefs>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-RETURN-4C</trackingId>
    </shippingInfo>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-25T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <timestampReceived>2027-04-25T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-4C-014</messageId>
      <inReplyTo>TNS-RC-4C-013</inReplyTo>
    </confirmationHeader>
    <action>ShippedReturn</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: LoanCompleted (StatusChange)**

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
      <timestamp>2027-04-28T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20180</supplyingAgencyRequestId>
      <messageId>NYU-RC-4C-015</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-04-28T10:00:00Z</lastChange>
    </statusInfo>
    <returnedItems>
      <itemId>EXAMPLE-ITEM-4C</itemId>
    </returnedItems>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-28T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10180</requestingAgencyRequestId>
      <timestampReceived>2027-04-28T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-4C-016</messageId>
      <inReplyTo>NYU-RC-4C-015</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

### 4B. Retry — establish a replacement transaction

At least one agency cannot manage the in-place conversion, but can process a new Request of the effective type. The original Request remains intact.

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10182</requestingAgencyRequestId>
      <messageId>TNS-RC-4R-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000026</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>EBook</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Loan</serviceType>
      <itemFormat>EPUB</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10182</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-4R-002</messageId>
      <inReplyTo>TNS-RC-4R-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryPossible (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10182</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20182</supplyingAgencyRequestId>
      <messageId>NYU-RC-4R-003</messageId>
      <inReplyTo>TNS-RC-4R-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryPossible</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <retryInfo>
      <edition>3</edition>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
      <retryBefore>2027-01-08T17:00:00Z</retryBefore>
      <retryAfter>2027-01-04T09:00:00Z</retryAfter>
    </retryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10182</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-4R-004</messageId>
      <inReplyTo>NYU-RC-4R-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Retry Request**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <messageId>TNS-RC-4R-005</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>Retry</requestType>
      <requestingAgencyPreviousRequestId>NNNS-10182</requestingAgencyPreviousRequestId>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
    <conditionInfo>
      <conditionSetId>NNNS-10183-C1</conditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <itemFormat>Printed</itemFormat>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
    </conditionInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-4R-006</messageId>
      <inReplyTo>TNS-RC-4R-005</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryAccepted (StatusChange)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10182</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20182</supplyingAgencyRequestId>
      <messageId>NYU-RC-4R-007</messageId>
      <inReplyTo>TNS-RC-4R-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryAccepted</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10182</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-4R-008</messageId>
      <inReplyTo>NYU-RC-4R-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: WillSupply (ConditionsAccepted)**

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
      <timestamp>2027-01-05T11:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20183</supplyingAgencyRequestId>
      <messageId>NYU-RC-4R-009</messageId>
      <inReplyTo>TNS-RC-4R-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>ConditionsAccepted</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T11:00:00Z</lastChange>
    </statusInfo>
    <conditionSetId>NNNS-10183-C1</conditionSetId>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T11:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T11:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-4R-010</messageId>
      <inReplyTo>NYU-RC-4R-009</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>ConditionsAccepted</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Loaned (StatusChange)**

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
      <timestamp>2027-01-10T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20183</supplyingAgencyRequestId>
      <messageId>NYU-RC-4R-011</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <lastChange>2027-01-10T10:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>NYU Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-supplier@example.org</email>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-10T10:00:00Z</dateSent>
      <itemId>EXAMPLE-ITEM-4R</itemId>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-OUT-4R</trackingId>
    </shippingInfo>
    <returnInfo>
      <returnAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </returnAgencyId>
      <name>NYU Libraries</name>
      <physicalAddress>
        <line1>200 Example Avenue</line1>
        <locality>New York</locality>
        <postalCode>10001</postalCode>
        <region>NY</region>
        <country>US</country>
        <name>NYU Libraries</name>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-10T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <timestampReceived>2027-01-10T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-4R-012</messageId>
      <inReplyTo>NYU-RC-4R-011</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Received**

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
      <timestamp>2027-01-13T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20183</supplyingAgencyRequestId>
      <messageId>TNS-RC-4R-013</messageId>
    </header>
    <action>Received</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-4R</itemId>
    </itemRefs>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-13T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <timestampReceived>2027-01-13T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-4R-014</messageId>
      <inReplyTo>TNS-RC-4R-013</inReplyTo>
    </confirmationHeader>
    <action>Received</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

Local event: create or associate the circulation item using the actual supplied resource (e.g., NCIP AcceptItem); manage patron checkout against the effective Loan.

**TNS → NYU: ShippedReturn**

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
      <timestamp>2027-04-25T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20183</supplyingAgencyRequestId>
      <messageId>TNS-RC-4R-015</messageId>
    </header>
    <action>ShippedReturn</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-4R</itemId>
    </itemRefs>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-RETURN-4R</trackingId>
    </shippingInfo>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-25T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <timestampReceived>2027-04-25T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-4R-016</messageId>
      <inReplyTo>TNS-RC-4R-015</inReplyTo>
    </confirmationHeader>
    <action>ShippedReturn</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: LoanCompleted (StatusChange)**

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
      <timestamp>2027-04-28T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20183</supplyingAgencyRequestId>
      <messageId>NYU-RC-4R-017</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-04-28T10:00:00Z</lastChange>
    </statusInfo>
    <returnedItems>
      <itemId>EXAMPLE-ITEM-4R</itemId>
    </returnedItems>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-28T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10183</requestingAgencyRequestId>
      <timestampReceived>2027-04-28T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-4R-018</messageId>
      <inReplyTo>NYU-RC-4R-017</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

## 5. Alternative edition

An implementation may bind inventory or locate data to the original bibliographic record.

### 5A. Conditional negotiation — preserve identifiers

Both agencies can manage the effective service within the original ISO transaction.

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <messageId>TNS-RC-5C-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-5C-002</messageId>
      <inReplyTo>TNS-RC-5C-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: ConditionsPending (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20190</supplyingAgencyRequestId>
      <messageId>NYU-RC-5C-003</messageId>
      <inReplyTo>TNS-RC-5C-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>ConditionsPending</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <conditionInfo>
      <conditionSetId>NNNS-10190-C1</conditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <itemFormat>Printed</itemFormat>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>4</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000033</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
    </conditionInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-5C-004</messageId>
      <inReplyTo>NYU-RC-5C-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: AcceptConditions**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20190</supplyingAgencyRequestId>
      <messageId>TNS-RC-5C-005</messageId>
      <inReplyTo>NYU-RC-5C-003</inReplyTo>
    </header>
    <action>AcceptConditions</action>
    <conditionSetId>NNNS-10190-C1</conditionSetId>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-5C-006</messageId>
      <inReplyTo>TNS-RC-5C-005</inReplyTo>
    </confirmationHeader>
    <action>AcceptConditions</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: WillSupply (StatusChange)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20190</supplyingAgencyRequestId>
      <messageId>NYU-RC-5C-007</messageId>
      <inReplyTo>TNS-RC-5C-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-5C-008</messageId>
      <inReplyTo>NYU-RC-5C-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Loaned (StatusChange)**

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
      <timestamp>2027-01-10T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20190</supplyingAgencyRequestId>
      <messageId>NYU-RC-5C-009</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <lastChange>2027-01-10T10:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>NYU Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-supplier@example.org</email>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-10T10:00:00Z</dateSent>
      <itemId>EXAMPLE-ITEM-5C</itemId>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-OUT-5C</trackingId>
    </shippingInfo>
    <returnInfo>
      <returnAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </returnAgencyId>
      <name>NYU Libraries</name>
      <physicalAddress>
        <line1>200 Example Avenue</line1>
        <locality>New York</locality>
        <postalCode>10001</postalCode>
        <region>NY</region>
        <country>US</country>
        <name>NYU Libraries</name>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-10T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <timestampReceived>2027-01-10T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-5C-010</messageId>
      <inReplyTo>NYU-RC-5C-009</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Received**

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
      <timestamp>2027-01-13T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20190</supplyingAgencyRequestId>
      <messageId>TNS-RC-5C-011</messageId>
    </header>
    <action>Received</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-5C</itemId>
    </itemRefs>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-13T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <timestampReceived>2027-01-13T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-5C-012</messageId>
      <inReplyTo>TNS-RC-5C-011</inReplyTo>
    </confirmationHeader>
    <action>Received</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

Local event: create or associate the circulation item using the actual supplied resource (e.g., NCIP AcceptItem); manage patron checkout against the effective Loan.

**TNS → NYU: ShippedReturn**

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
      <timestamp>2027-04-25T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20190</supplyingAgencyRequestId>
      <messageId>TNS-RC-5C-013</messageId>
    </header>
    <action>ShippedReturn</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-5C</itemId>
    </itemRefs>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-RETURN-5C</trackingId>
    </shippingInfo>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-25T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <timestampReceived>2027-04-25T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-5C-014</messageId>
      <inReplyTo>TNS-RC-5C-013</inReplyTo>
    </confirmationHeader>
    <action>ShippedReturn</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: LoanCompleted (StatusChange)**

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
      <timestamp>2027-04-28T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20190</supplyingAgencyRequestId>
      <messageId>NYU-RC-5C-015</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-04-28T10:00:00Z</lastChange>
    </statusInfo>
    <returnedItems>
      <itemId>EXAMPLE-ITEM-5C</itemId>
    </returnedItems>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-28T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10190</requestingAgencyRequestId>
      <timestampReceived>2027-04-28T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-5C-016</messageId>
      <inReplyTo>NYU-RC-5C-015</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

### 5B. Retry — establish a replacement transaction

At least one agency cannot manage the in-place conversion, but can process a new Request of the effective type. The original Request remains intact.

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10192</requestingAgencyRequestId>
      <messageId>TNS-RC-5R-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10192</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-5R-002</messageId>
      <inReplyTo>TNS-RC-5R-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryPossible (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10192</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20192</supplyingAgencyRequestId>
      <messageId>NYU-RC-5R-003</messageId>
      <inReplyTo>TNS-RC-5R-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryPossible</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <retryInfo>
      <edition>4</edition>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>4</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000033</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
      <retryBefore>2027-01-08T17:00:00Z</retryBefore>
      <retryAfter>2027-01-04T09:00:00Z</retryAfter>
    </retryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10192</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-5R-004</messageId>
      <inReplyTo>NYU-RC-5R-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Retry Request**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <messageId>TNS-RC-5R-005</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>4</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000033</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>Retry</requestType>
      <requestingAgencyPreviousRequestId>NNNS-10192</requestingAgencyPreviousRequestId>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-5R-006</messageId>
      <inReplyTo>TNS-RC-5R-005</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryAccepted (StatusChange)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10192</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20192</supplyingAgencyRequestId>
      <messageId>NYU-RC-5R-007</messageId>
      <inReplyTo>TNS-RC-5R-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryAccepted</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10192</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-5R-008</messageId>
      <inReplyTo>NYU-RC-5R-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: WillSupply (RequestResponse)**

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
      <timestamp>2027-01-05T11:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20193</supplyingAgencyRequestId>
      <messageId>NYU-RC-5R-009</messageId>
      <inReplyTo>TNS-RC-5R-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-05T11:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T11:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T11:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-5R-010</messageId>
      <inReplyTo>NYU-RC-5R-009</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Loaned (StatusChange)**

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
      <timestamp>2027-01-10T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20193</supplyingAgencyRequestId>
      <messageId>NYU-RC-5R-011</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <lastChange>2027-01-10T10:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>NYU Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-supplier@example.org</email>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-10T10:00:00Z</dateSent>
      <itemId>EXAMPLE-ITEM-5R</itemId>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-OUT-5R</trackingId>
    </shippingInfo>
    <returnInfo>
      <returnAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </returnAgencyId>
      <name>NYU Libraries</name>
      <physicalAddress>
        <line1>200 Example Avenue</line1>
        <locality>New York</locality>
        <postalCode>10001</postalCode>
        <region>NY</region>
        <country>US</country>
        <name>NYU Libraries</name>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-10T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <timestampReceived>2027-01-10T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-5R-012</messageId>
      <inReplyTo>NYU-RC-5R-011</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Received**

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
      <timestamp>2027-01-13T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20193</supplyingAgencyRequestId>
      <messageId>TNS-RC-5R-013</messageId>
    </header>
    <action>Received</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-5R</itemId>
    </itemRefs>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-13T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <timestampReceived>2027-01-13T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-5R-014</messageId>
      <inReplyTo>TNS-RC-5R-013</inReplyTo>
    </confirmationHeader>
    <action>Received</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

Local event: create or associate the circulation item using the actual supplied resource (e.g., NCIP AcceptItem); manage patron checkout against the effective Loan.

**TNS → NYU: ShippedReturn**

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
      <timestamp>2027-04-25T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20193</supplyingAgencyRequestId>
      <messageId>TNS-RC-5R-015</messageId>
    </header>
    <action>ShippedReturn</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-5R</itemId>
    </itemRefs>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-RETURN-5R</trackingId>
    </shippingInfo>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-25T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <timestampReceived>2027-04-25T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-5R-016</messageId>
      <inReplyTo>TNS-RC-5R-015</inReplyTo>
    </confirmationHeader>
    <action>ShippedReturn</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: LoanCompleted (StatusChange)**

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
      <timestamp>2027-04-28T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20193</supplyingAgencyRequestId>
      <messageId>NYU-RC-5R-017</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-04-28T10:00:00Z</lastChange>
    </statusInfo>
    <returnedItems>
      <itemId>EXAMPLE-ITEM-5R</itemId>
    </returnedItems>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-28T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10193</requestingAgencyRequestId>
      <timestampReceived>2027-04-28T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-5R-018</messageId>
      <inReplyTo>NYU-RC-5R-017</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

## 6. RetryPossible — manual-processing and exception branches

The following independent chains use the Copy-to-Loan case. RetryPossible is not a commitment to supply and no concurrent fulfillment of the predecessor is permitted.

### 6A. Local duplicate check blocks automated retry; staff resolves and submits

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10201</requestingAgencyRequestId>
      <messageId>TNS-RC-6A-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <pagesRequested>1-400</pagesRequested>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Copy</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10201</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-6A-002</messageId>
      <inReplyTo>TNS-RC-6A-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryPossible (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10201</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20201</supplyingAgencyRequestId>
      <messageId>NYU-RC-6A-003</messageId>
      <inReplyTo>TNS-RC-6A-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryPossible</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <retryInfo>
      <edition>3</edition>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
      <retryBefore>2027-01-08T17:00:00Z</retryBefore>
      <retryAfter>2027-01-04T09:00:00Z</retryAfter>
    </retryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10201</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6A-004</messageId>
      <inReplyTo>NYU-RC-6A-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

The requester’s local duplicate check incorrectly blocks automatic creation of the replacement. No Request was transmitted, no error confirmation is generated and the supplier remains RetryPossible. Staff checks status before resolving the local block.

**TNS → NYU: StatusRequest**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10201</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20201</supplyingAgencyRequestId>
      <messageId>TNS-RC-6A-005</messageId>
      <inReplyTo>NYU-RC-6A-003</inReplyTo>
    </header>
    <action>StatusRequest</action>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10201</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-6A-006</messageId>
      <inReplyTo>TNS-RC-6A-005</inReplyTo>
    </confirmationHeader>
    <action>StatusRequest</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryPossible (StatusRequestResponse)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10201</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20201</supplyingAgencyRequestId>
      <messageId>NYU-RC-6A-007</messageId>
      <inReplyTo>TNS-RC-6A-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusRequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryPossible</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10201</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6A-008</messageId>
      <inReplyTo>NYU-RC-6A-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusRequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

Staff clears the local duplicate issue and submits the legitimate correlated retry before the offer expires.

**TNS → NYU: Retry Request**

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
      <timestamp>2027-01-06T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <messageId>TNS-RC-6A-009</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>Retry</requestType>
      <requestingAgencyPreviousRequestId>NNNS-10201</requestingAgencyPreviousRequestId>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
    <conditionInfo>
      <conditionSetId>NNNS-10202-C1</conditionSetId>
      <proposalExpiresAt>2027-01-08T17:00:00Z</proposalExpiresAt>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <itemFormat>Printed</itemFormat>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
    </conditionInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-06T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <timestampReceived>2027-01-06T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-6A-010</messageId>
      <inReplyTo>TNS-RC-6A-009</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryAccepted (StatusChange)**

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
      <timestamp>2027-01-06T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10201</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20201</supplyingAgencyRequestId>
      <messageId>NYU-RC-6A-011</messageId>
      <inReplyTo>TNS-RC-6A-009</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryAccepted</status>
      <lastChange>2027-01-06T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-06T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10201</requestingAgencyRequestId>
      <timestampReceived>2027-01-06T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6A-012</messageId>
      <inReplyTo>NYU-RC-6A-011</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: WillSupply (ConditionsAccepted)**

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
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20202</supplyingAgencyRequestId>
      <messageId>NYU-RC-6A-013</messageId>
      <inReplyTo>TNS-RC-6A-009</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>ConditionsAccepted</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>WillSupply</status>
      <lastChange>2027-01-06T11:00:00Z</lastChange>
    </statusInfo>
    <conditionSetId>NNNS-10202-C1</conditionSetId>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-06T11:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <timestampReceived>2027-01-06T11:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6A-014</messageId>
      <inReplyTo>NYU-RC-6A-013</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>ConditionsAccepted</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Loaned (StatusChange)**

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
      <timestamp>2027-01-10T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20202</supplyingAgencyRequestId>
      <messageId>NYU-RC-6A-015</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <lastChange>2027-01-10T10:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>200 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>NYU Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-supplier@example.org</email>
    </supplierInfo>
    <deliveryInfo>
      <dateSent>2027-01-10T10:00:00Z</dateSent>
      <itemId>EXAMPLE-ITEM-6A</itemId>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-OUT-6A</trackingId>
    </shippingInfo>
    <returnInfo>
      <returnAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </returnAgencyId>
      <name>NYU Libraries</name>
      <physicalAddress>
        <line1>200 Example Avenue</line1>
        <locality>New York</locality>
        <postalCode>10001</postalCode>
        <region>NY</region>
        <country>US</country>
        <name>NYU Libraries</name>
      </physicalAddress>
    </returnInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-10T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <timestampReceived>2027-01-10T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6A-016</messageId>
      <inReplyTo>NYU-RC-6A-015</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Received**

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
      <timestamp>2027-01-13T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20202</supplyingAgencyRequestId>
      <messageId>TNS-RC-6A-017</messageId>
    </header>
    <action>Received</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-6A</itemId>
    </itemRefs>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-13T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <timestampReceived>2027-01-13T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-6A-018</messageId>
      <inReplyTo>TNS-RC-6A-017</inReplyTo>
    </confirmationHeader>
    <action>Received</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

Local event: create or associate the circulation item using the actual supplied resource (e.g., NCIP AcceptItem); manage patron checkout against the effective Loan.

**TNS → NYU: ShippedReturn**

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
      <timestamp>2027-04-25T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20202</supplyingAgencyRequestId>
      <messageId>TNS-RC-6A-019</messageId>
    </header>
    <action>ShippedReturn</action>
    <itemRefs>
      <itemId>EXAMPLE-ITEM-6A</itemId>
    </itemRefs>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-RETURN-6A</trackingId>
    </shippingInfo>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-25T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <timestampReceived>2027-04-25T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-6A-020</messageId>
      <inReplyTo>TNS-RC-6A-019</inReplyTo>
    </confirmationHeader>
    <action>ShippedReturn</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: LoanCompleted (StatusChange)**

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
      <timestamp>2027-04-28T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20202</supplyingAgencyRequestId>
      <messageId>NYU-RC-6A-021</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-04-28T10:00:00Z</lastChange>
    </statusInfo>
    <returnedItems>
      <itemId>EXAMPLE-ITEM-6A</itemId>
    </returnedItems>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-04-28T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10202</requestingAgencyRequestId>
      <timestampReceived>2027-04-28T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6A-022</messageId>
      <inReplyTo>NYU-RC-6A-021</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

### 6B. Staff declines the offer

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10211</requestingAgencyRequestId>
      <messageId>TNS-RC-6B-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <pagesRequested>1-400</pagesRequested>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Copy</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10211</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-6B-002</messageId>
      <inReplyTo>TNS-RC-6B-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryPossible (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10211</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20211</supplyingAgencyRequestId>
      <messageId>NYU-RC-6B-003</messageId>
      <inReplyTo>TNS-RC-6B-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryPossible</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <retryInfo>
      <edition>3</edition>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
      <retryBefore>2027-01-08T17:00:00Z</retryBefore>
      <retryAfter>2027-01-04T09:00:00Z</retryAfter>
    </retryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10211</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6B-004</messageId>
      <inReplyTo>NYU-RC-6B-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Cancel**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10211</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20211</supplyingAgencyRequestId>
      <messageId>TNS-RC-6B-005</messageId>
      <inReplyTo>NYU-RC-6B-003</inReplyTo>
    </header>
    <action>Cancel</action>
  </requestingAgencyMessage>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10211</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-6B-006</messageId>
      <inReplyTo>TNS-RC-6B-005</inReplyTo>
    </confirmationHeader>
    <action>Cancel</action>
  </requestingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Cancelled (CancelResponse)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10211</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20211</supplyingAgencyRequestId>
      <messageId>NYU-RC-6B-007</messageId>
      <inReplyTo>TNS-RC-6B-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>CancelResponse</reasonForMessage>
      <answerYesNo>Y</answerYesNo>
    </messageInfo>
    <statusInfo>
      <status>Cancelled</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10211</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6B-008</messageId>
      <inReplyTo>NYU-RC-6B-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>CancelResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

The requester may now pursue another supplier as a separate authorized attempt. No RetryAccepted is inferred.

### 6C. Retry opportunity expires

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10221</requestingAgencyRequestId>
      <messageId>TNS-RC-6C-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <pagesRequested>1-400</pagesRequested>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Copy</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10221</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-6C-002</messageId>
      <inReplyTo>TNS-RC-6C-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryPossible (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10221</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20221</supplyingAgencyRequestId>
      <messageId>NYU-RC-6C-003</messageId>
      <inReplyTo>TNS-RC-6C-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryPossible</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <retryInfo>
      <edition>3</edition>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <dueDate>2027-05-01T17:00:00Z</dueDate>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
      <retryBefore>2027-01-08T17:00:00Z</retryBefore>
      <retryAfter>2027-01-04T09:00:00Z</retryAfter>
    </retryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10221</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6C-004</messageId>
      <inReplyTo>NYU-RC-6C-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Unfilled (StatusChange)**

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
      <timestamp>2027-01-08T18:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10221</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20221</supplyingAgencyRequestId>
      <messageId>NYU-RC-6C-005</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
      <note>Retry offer expired; no replacement established.</note>
    </messageInfo>
    <statusInfo>
      <status>Unfilled</status>
      <lastChange>2027-01-08T18:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-08T18:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10221</requestingAgencyRequestId>
      <timestampReceived>2027-01-08T18:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6C-006</messageId>
      <inReplyTo>NYU-RC-6C-005</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

No replacement is submitted. No default deadline is invented where retryBefore was absent.

### 6D. Replacement established, but subsequently unfilled

**TNS → NYU: New Request**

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
      <timestamp>2027-01-04T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10231</requestingAgencyRequestId>
      <messageId>TNS-RC-6D-001</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <pagesRequested>1-400</pagesRequested>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <serviceType>Copy</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10231</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-6D-002</messageId>
      <inReplyTo>TNS-RC-6D-001</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryPossible (RequestResponse)**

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
      <timestamp>2027-01-04T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10231</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20231</supplyingAgencyRequestId>
      <messageId>NYU-RC-6D-003</messageId>
      <inReplyTo>TNS-RC-6D-001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryPossible</status>
      <lastChange>2027-01-04T10:00:00Z</lastChange>
    </statusInfo>
    <retryInfo>
      <edition>3</edition>
      <itemFormat>Printed</itemFormat>
      <serviceType>Loan</serviceType>
      <publicationType>Book</publicationType>
      <bibliographicInfo>
        <title>Studies in Material Culture</title>
        <author>Alex Example</author>
        <edition>3</edition>
        <bibliographicItemId>
          <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
          <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
        </bibliographicItemId>
      </bibliographicInfo>
      <requestedDeliveryInfo>
        <address>
          <physicalAddress>
            <line1>100 Example Avenue</line1>
            <locality>New York</locality>
            <postalCode>10001</postalCode>
            <region>NY</region>
            <country>US</country>
            <name>The New School Libraries</name>
          </physicalAddress>
        </address>
      </requestedDeliveryInfo>
      <retryBefore>2027-01-08T17:00:00Z</retryBefore>
      <retryAfter>2027-01-04T09:00:00Z</retryAfter>
    </retryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-04T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10231</requestingAgencyRequestId>
      <timestampReceived>2027-01-04T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6D-004</messageId>
      <inReplyTo>NYU-RC-6D-003</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**TNS → NYU: Retry Request**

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
      <timestamp>2027-01-05T09:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10232</requestingAgencyRequestId>
      <messageId>TNS-RC-6D-005</messageId>
    </header>
    <bibliographicInfo>
      <title>Studies in Material Culture</title>
      <author>Alex Example</author>
      <edition>3</edition>
      <bibliographicItemId>
        <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
        <bibliographicItemIdentifier>9780000000019</bibliographicItemIdentifier>
      </bibliographicItemId>
    </bibliographicInfo>
    <publicationInfo>
      <publicationType>Book</publicationType>
    </publicationInfo>
    <serviceInfo>
      <requestType>Retry</requestType>
      <requestingAgencyPreviousRequestId>NNNS-10231</requestingAgencyPreviousRequestId>
      <serviceType>Loan</serviceType>
      <itemFormat>Printed</itemFormat>
      <needBeforeDate>2027-01-20T17:00:00Z</needBeforeDate>
    </serviceInfo>
    <requestedDeliveryInfo>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
    </requestedDeliveryInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyCode>
      <name>The New School Libraries</name>
      <address>
        <physicalAddress>
          <line1>100 Example Avenue</line1>
          <locality>New York</locality>
          <postalCode>10001</postalCode>
          <region>NY</region>
          <country>US</country>
          <name>The New School Libraries</name>
        </physicalAddress>
      </address>
      <email>ill-requester@example.org</email>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>

```

**NYU → TNS: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T09:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10232</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T09:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>NYU-RC-6D-006</messageId>
      <inReplyTo>TNS-RC-6D-005</inReplyTo>
    </confirmationHeader>
  </requestConfirmation>
</ISO18626Message>

```

**NYU → TNS: RetryAccepted (StatusChange)**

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
      <timestamp>2027-01-05T10:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10231</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20231</supplyingAgencyRequestId>
      <messageId>NYU-RC-6D-007</messageId>
      <inReplyTo>TNS-RC-6D-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>StatusChange</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>RetryAccepted</status>
      <lastChange>2027-01-05T10:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T10:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10231</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6D-008</messageId>
      <inReplyTo>NYU-RC-6D-007</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>StatusChange</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

**NYU → TNS: Unfilled (RequestResponse)**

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
      <timestamp>2027-01-05T11:00:00Z</timestamp>
      <requestingAgencyRequestId>NNNS-10232</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-20232</supplyingAgencyRequestId>
      <messageId>NYU-RC-6D-009</messageId>
      <inReplyTo>TNS-RC-6D-005</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>RequestResponse</reasonForMessage>
      <note>Alternative resource unavailable</note>
    </messageInfo>
    <statusInfo>
      <status>Unfilled</status>
      <lastChange>2027-01-05T11:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>

```

**TNS → NYU: confirmation**

```xml

<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" ill:version="2027">
  <supplyingAgencyMessageConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T11:00:01Z</timestamp>
      <requestingAgencyRequestId>NNNS-10232</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T11:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>TNS-RC-6D-010</messageId>
      <inReplyTo>NYU-RC-6D-009</inReplyTo>
    </confirmationHeader>
    <reasonForMessage>RequestResponse</reasonForMessage>
  </supplyingAgencyMessageConfirmation>
</ISO18626Message>

```

The predecessor remains RetryAccepted. The replacement alone is Unfilled. A remote rejection before establishment is a distinct case: the predecessor stays RetryPossible, and the precise error confirmation is reserved for the protocol-wide error sprint.
