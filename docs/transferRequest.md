# Transfer request

**ISO 18626:2027 — Draft, 30 December 2026**  
**Status:** Proposed normative text and illustrative message chains for committee review.  
**Schema baseline:** ISO-18626-2027-undo.xsd. Only two new reasonForMessage values are proposed in this document. No cumulative XSD amendment has yet been made.

## 1 Scope

TransferRequest enables a resource sharing system to transfer management of a request to another resource sharing system while retaining a correlated local record for fulfillment visibility and designated operational events.

The originating system and receiving system MAY serve the same institution or operate under authorized arrangements on its behalf. TransferRequest SHALL NOT be interpreted as changing the originating requesting institution, transferring a physical item, changing the requested service, or transferring ownership of an existing loan or financial obligation.

This workflow SHALL be limited to requests for which no established supplier commitment, dispatch, accepted condition set or unresolved supplier obligation requires migration. Transfer of active transactions, outstanding loans or financial obligations is outside the scope of this amendment. An originating system SHALL resolve any existing supplier commitment before initiating a transfer.

The receiving system, after accepting the transfer, SHALL assume responsibility for request management, including supplier selection and communication with actual supplying institutions. The originating system MAY retain a correlated record for visibility and the operational events defined in Section 6. It SHALL NOT independently pursue fulfillment of the same transferred request or remotely manage supplier selection, renewal, recall, negotiation, cancellation, financial reconciliation, loss, damage or Undo in the receiving system under this workflow.

## 2 Identity and correlation

The existing namespace-qualified agency identifier model SHALL be used. A requesting institution MAY have distinct operational identifiers in different systems or networks. Where those identifiers are used to identify the parties to the transfer exchange, the originating and receiving system identities SHALL be unambiguous within their respective identifier schemes. The institutional identifier in requestingAgencyInfo SHALL continue to identify the originating institution. Alternate identifiers SHALL describe that institution.

No independent system identifier is introduced. Identifier assignment, endpoints, authentication and authorization remain distinct. An identifier, namespace, alternate identifier or network membership SHALL NOT of itself establish authority to act on a request.

For a transfer exchange, the originating system occupies the requesting protocol role and the receiving system occupies the supplying protocol role. This role assignment SHALL NOT identify the receiving system as the institution that physically supplies material. A Request with requestSubType TransferRequest MAY omit supplyingAgencyId when the receiving peer is unambiguously established by the authorized exchange. Where known, the receiving peer's namespace-qualified identifier SHOULD be supplied. Subsequent agency messages SHALL identify both established protocol peers.

| Element | Occurrence | Application |
|---|---|---|
| requestSubType | Mandatory for transfer initiation | TransferRequest, within serviceInfo. Other compatible subtype values retain their existing meanings. |
| requestingAgencyRequestId | Mandatory | Identifier assigned by the originating system for the transfer exchange. |
| supplyingAgencyRequestId | Mandatory on TransferAccepted and subsequent business messages | Identifier assigned by the receiving system for this exchange. MAY be absent on rejection if none was assigned. |
| messageId | Mandatory | Sender-assigned message identifier under the common correlation rules. |
| inReplyTo | Mandatory for confirmations and transfer decisions | Correlates the specific message confirmed or decided upon. Other correlated messages use the existing requirements. |
| requestReference | As applicable within existing structures | Identifies a related request using its assigning agency and local request identifier. |

The two exchange identifiers SHALL be retained throughout the transfer relationship. The receiving system SHALL maintain separate correlation for its dealings with actual supplying institutions; it SHALL NOT replace the transfer exchange identifier with a downstream supplier identifier or use an identifier from the originating system as though it were assigned by the actual supplier.

## 3 Transfer decision

TransferRequest SHALL use the existing Request message. RequestConfirmation acknowledges the incoming message under the general confirmation contract; it SHALL NOT constitute acceptance of management responsibility.

The receiving system SHALL communicate a business decision using a Supplying Agency Message.

| reasonForMessage | Meaning |
|---|---|
| TransferAccepted | The receiving system has accepted management responsibility and has assigned an identifier for the transfer relationship. |
| TransferRejected | The receiving system has declined management responsibility. |

TransferAccepted SHALL contain the two exchange identifiers and inReplyTo referring to the TransferRequest message. TransferRejected SHALL refer to the same originating request and transfer message. Neither decision SHALL of itself assert physical or electronic fulfillment. statusInfo MAY be omitted.

Where eligible transfer information is insufficient, the receiving system SHALL distinguish a business rejection from a protocol validation or processing error. A syntactically invalid message or an unsupported mustUnderstand extension is handled under the applicable confirmation and error rules; it SHALL NOT be treated as a successfully accepted business transfer. A well-formed request that cannot be managed MAY receive TransferRejected.

The originating system SHALL NOT continue independently seeking fulfillment while the transfer outcome is uncertain. After rejection, the originating system retains management responsibility and MAY pursue fulfillment or initiate another distinct transfer attempt. Retransmission of an identical logical message SHALL preserve its messageId and SHALL NOT create a duplicate transfer. A corrected submission following rejection SHALL be distinguishable from retransmission of the rejected message.

The receiving system SHALL make its transfer decision durable before acting on that decision; its acceptance and subsequent fulfillment obligations SHALL NOT be lost merely because a response has not reached the originating system. Uncertain, late or contradictory outcomes SHALL be reconciled under the protocol-wide error handling and correlation rules. No implicit acceptance, automatic reversion of management responsibility or second concurrent supplier search is introduced.

## 4 Target-specific requirements and extensions

Where the required information can be expressed using standardized elements, implementations SHOULD use those elements. In particular, an ordered set of candidate suppliers MAY be expressed using repeatable supplierInfo, supplierCode and sortOrder. The candidate list SHALL NOT itself establish a mandate to contact a supplier or imply a transfer of authority inconsistent with the receiving system's policy.

An implementation MAY require additional data for automated processing. Target-specific data not represented by core structures MAY be conveyed using the existing extensions mechanism. A vendor or network MAY define and maintain its own namespace, schema and extension versions.

An extension SHALL NOT redefine the meaning of a core element, action, status or standardized transaction rule. Extensions SHALL NOT be used to circumvent the limitations on originating-system actions or to introduce inconsistent management authority. The supplying implementation SHALL process extensions in accordance with the applicable processingLevel and extensionVersion rules. An unknown or unprocessable mustUnderstand extension SHALL be handled pursuant to those rules and shall not be silently ignored.

Before initiating a transfer, the originating system SHOULD consult the applicable implementer profile or otherwise know the receiving system's supported and required data. The profile amendment SHALL be considered for publication of:

- supported TransferRequest capabilities and originating-system operational actions;
- required or conditionally required core data for acceptance and for automation;
- required or conditionally required target-specific extension namespaces, versions, schema references and processing rules;
- applicable identifier schemes and format constraints;
- whether the receiving system can generate a candidate list or rota when none is supplied;
- behavior when additional information is absent (derive automatically, accept for manual processing, or reject).

Implementer profiles SHALL NOT override core normative semantics. This amendment does not prescribe the profile delivery mechanism, a rota algorithm, the content of vendor-specific extension schemas or the format in which applications maintain a rota internally.

| Information availability | Proposed business outcome |
|---|---|
| All necessary data is available, or the receiving system can derive missing routing information | TransferAccepted; automatic processing MAY follow. |
| Data is absent but the receiving system can accept management and arrange manual processing | TransferAccepted; communicate the need for manual processing through a Notification. |
| The receiving system cannot assume management with the available data | TransferRejected, with an explanation of unmet requirements. |
| The message or a mustUnderstand extension is invalid or unsupported before acceptance | Applicable protocol rejection/error response; no business acceptance. |

Manual processing SHALL NOT be represented as a new fulfillment status. Human-directed explanations MAY use humanCommunication; implementations MAY publish structured network-specific details using extensions. The general error-handling sprint will determine whether additional shared machine-readable diagnostics are needed.

## 5 Fulfillment reporting

The receiving system SHALL manage fulfillment in its own system and communicate relevant progress and outcomes to the originating system. A Notification MAY carry existing supplier review or reported status information. Where the receiving system reports the aggregate fulfillment outcome of the transfer exchange, statusInfo SHALL represent the authoritative aggregate outcome determined by the managing system. reportedStatusInfo MAY identify the status of an individual downstream exchange; a candidate's outcome SHALL NOT be mistaken for the aggregate result.

Upon fulfillment, the receiving system SHALL identify the actual supplying institution and provide applicable delivery information, due date, physical item identifiers, and known shipment information. The applicable supplierInfo provisions retain their meanings. Where returnInfo communicates a specific authorized return destination, that destination takes precedence over descriptive supplier addresses.

The originating system SHALL NOT treat receipt of a status report as permission to manage an independent supplier transaction. Downstream supplier information SHALL NOT replace the managing peer in the established transfer exchange.

If all eligible supplier selection is exhausted and the receiving system cannot fulfill the request, it SHALL communicate Unfilled as its aggregate outcome. Management responsibility SHALL NOT automatically revert to the originating system. This amendment does not define automatic re-transfer.

## 6 Local operational events

After TransferAccepted, the originating system MAY communicate the following Requesting Agency Messages to its managing peer, where supported:

| Action | Application |
|---|---|
| Received | Reports actual receipt of a physical item or successful receipt of an electronic document or license/link, as applicable. Does not assert patron use. |
| ShippedReturn | Reports actual return dispatch of physical material; MAY include itemRefs and shippingInfo as applicable. |
| Notification | Communicates human correspondence and relevant informational events, including through authorized extensions. |

The originating system SHALL use the identifiers of the accepted transfer exchange when communicating these events. Item references SHALL identify the items supplied under the applicable fulfillment, not local substitute identifiers. The receiving system SHALL correlate and process the event in its own system and MAY communicate the applicable event to the actual supplier in the separate downstream exchange using the correct identifiers. Duplicates SHALL NOT repeat business effects. Protocol confirmation of the event SHALL NOT itself assert successful application or downstream receipt.

Received SHALL NOT be interpreted as a second loan or copy fulfillment. ShippedReturn SHALL NOT be interpreted as confirmation of receipt by the supplier or LoanCompleted. The receiving system SHALL communicate the appropriate aggregate outcome when it is established.

Notification SHALL NOT be used to circumvent the limited operational scope of this amendment. Other business-management actions, including Lost, Damaged, Found, renewal, recall, cancellation, financial negotiation and Undo, are not specified for the originating system on a transfer exchange in this revision. They remain part of ordinary resource sharing workflows between the managing system and the actual supplier where applicable.

Support for local operational actions and reporting capabilities SHALL be disclosed through the applicable implementer profile or otherwise agreed between the systems.

## 7 Schema implications

The only proposed new vocabulary is TransferAccepted and TransferRejected in type_reasonForMessage. No new request subtype, action, fulfillment status, system identifier, routing string or core extension field is introduced.

Existing header fields, agencyIdType with scheme, requestingAgencyInfo, supplierInfo, requestReference, reportedStatusInfo, deliveryInfo, returnInfo, shippingInfo, itemRefs, messageId, inReplyTo and extensions are reused. Requirements conditional on the transfer workflow SHALL be enforced by implementations; XSD 1.0 structural validity alone does not establish conformance.

## Annex A (informative) — Physical loan message chain

The New School transfers an uncommitted request from ReShare (RS-10150) to WorldShare (WS-50027). NYU ultimately supplies the book under NYU-20482. The symbols, addresses, namespace URIs and implementation details in these examples are illustrative, not official vendor integration specifications.

| Step | Direction | Message | Identifier correlation |
|---|---|---|---|
| 1 | ReShare → WorldShare | Request with TransferRequest | RS-10150; RS-M001 |
| 2 | WorldShare → ReShare | RequestConfirmation OK | WS-M001 references RS-M001; no management acceptance |
| 3 | WorldShare → ReShare | TransferAccepted | WS-M002 references RS-M001; RS-10150 / WS-50027 |
| 4 | WorldShare → NYU | Ordinary Request | Separate downstream request WS-70010 |
| 5 | NYU → WorldShare | Loaned with delivery and supplier details | WS-70010 / NYU-20482 |
| 6 | WorldShare → ReShare | Notification with aggregate Loaned and reported supplier status | RS-10150 / WS-50027 |
| 7 | ReShare → WorldShare | Received | RS-10150 / WS-50027; item reference |
| 8 | WorldShare → NYU | Received, where applicable | WS-70010 / NYU-20482 |
| 9 | ReShare → WorldShare | Notification concerning return arrangements (informational only) | RS-10150 / WS-50027 |
| 10 | ReShare → WorldShare | ShippedReturn | RS-10150 / WS-50027; item and tracking references |
| 11 | WorldShare → NYU | ShippedReturn, where applicable | WS-70010 / NYU-20482 |
| 12 | NYU → WorldShare | LoanCompleted after actual return receipt | WS-70010 / NYU-20482 |
| 13 | WorldShare → ReShare | Notification with aggregate LoanCompleted | RS-10150 / WS-50027 |

Each business message is separately confirmed. Confirmations other than the initial RequestConfirmation are omitted from the table for clarity. No downstream supplier identifier is used as the managing system's transfer request identifier.

### A.1 Selected complete XML messages

The examples use the 2027 namespace. TransferAccepted and TransferRejected are proposed values. The baseline XSD does not yet contain them.

#### A.1.1 Transfer initiation (with illustrative target-specific extension)

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 xmlns:oclc="https://example.org/oclc/transfer"
                 ill:version="2027">
  <request>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:00:00Z</timestamp>
      <requestingAgencyRequestId>RS-10150</requestingAgencyRequestId>
      <messageId>RS-M001</messageId>
    </header>
    <bibliographicInfo>
      <title>Illustrative monograph</title>
    </bibliographicInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <requestSubType>TransferRequest</requestSubType>
      <serviceType>Loan</serviceType>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyCode>
      <alternateAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </alternateAgencyId>
      <alternateAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </alternateAgencyId>
      <name>The New School Libraries</name>
    </requestingAgencyInfo>
    <extensions>
      <extension>
        <processingLevel>mustUnderstand</processingLevel>
        <extensionVersion>1.0</extensionVersion>
        <oclc:transferParameters>
          <oclc:lenderString>ABC,DEF,GHI</oclc:lenderString>
        </oclc:transferParameters>
      </extension>
    </extensions>
  </request>
</ISO18626Message>
```

#### A.1.2 RequestConfirmation (not a transfer decision)

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <requestConfirmation>
    <confirmationHeader>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:00:01Z</timestamp>
      <requestingAgencyRequestId>RS-10150</requestingAgencyRequestId>
      <timestampReceived>2027-01-05T14:00:00Z</timestampReceived>
      <messageStatus>OK</messageStatus>
      <messageId>WS-M001</messageId>
      <inReplyTo>RS-M001</inReplyTo>
    </confirmationHeader>

  </requestConfirmation>
</ISO18626Message>
```

#### A.1.3 TransferAccepted

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:01:00Z</timestamp>
      <requestingAgencyRequestId>RS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>WS-50027</supplyingAgencyRequestId>
      <messageId>WS-M002</messageId>
      <inReplyTo>RS-M001</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>TransferAccepted</reasonForMessage>
    </messageInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### A.1.4 Fulfillment report

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-15T14:00:00Z</timestamp>
      <requestingAgencyRequestId>RS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>WS-50027</supplyingAgencyRequestId>
      <messageId>WS-M003</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>Loaned</status>
      <dueDate>2027-03-01T23:59:59Z</dueDate>
      <lastChange>2027-01-15T14:00:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>Example Library Street</line1>
          <locality>New York</locality>
          <region>NY</region>
          <country>USA</country>
        </physicalAddress>
      </address>
    </supplierInfo>
    <reportedStatusInfo>
      <requestReference>
        <agencyId>
          <agencyIdType>ISIL</agencyIdType>
          <agencyIdValue>US-nnu</agencyIdValue>
        </agencyId>
        <requestId>NYU-20482</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <statusInfo>
        <status>Loaned</status>
        <dueDate>2027-03-01T23:59:59Z</dueDate>
        <lastChange>2027-01-15T14:00:00Z</lastChange>
      </statusInfo>
    </reportedStatusInfo>
    <deliveryInfo>
      <dateSent>2027-01-15T14:00:00Z</dateSent>
      <itemId>39000012345678</itemId>
      <serviceType>Loan</serviceType>
    </deliveryInfo>
    <shippingInfo>
      <courierName>UPS</courierName>
      <trackingId>EXAMPLE-0001</trackingId>
    </shippingInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### A.1.5 Received at the originating system

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-18T15:00:00Z</timestamp>
      <requestingAgencyRequestId>RS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>WS-50027</supplyingAgencyRequestId>
      <messageId>RS-M002</messageId>
    </header>
    <action>Received</action>
    <itemRefs>
      <itemId>39000012345678</itemId>
    </itemRefs>
  </requestingAgencyMessage>
</ISO18626Message>
```

#### A.1.6 Human communication

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-02-20T15:00:00Z</timestamp>
      <requestingAgencyRequestId>RS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>WS-50027</supplyingAgencyRequestId>
      <messageId>RS-M003</messageId>
    </header>
    <action>Notification</action>
    <humanCommunication>
      <message>The book will be returned in a consolidated shipment.</message>
    </humanCommunication>
  </requestingAgencyMessage>
</ISO18626Message>
```

#### A.1.7 ShippedReturn

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-02-21T15:00:00Z</timestamp>
      <requestingAgencyRequestId>RS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>WS-50027</supplyingAgencyRequestId>
      <messageId>RS-M004</messageId>
    </header>
    <action>ShippedReturn</action>
    <itemRefs>
      <itemId>39000012345678</itemId>
    </itemRefs>
    <shippingInfo>
      <trackingId>EXAMPLE-RETURN-01</trackingId>
    </shippingInfo>
  </requestingAgencyMessage>
</ISO18626Message>
```

#### A.1.8 Aggregate completion after actual supplier receipt

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-02-25T16:00:00Z</timestamp>
      <requestingAgencyRequestId>RS-10150</requestingAgencyRequestId>
      <supplyingAgencyRequestId>WS-50027</supplyingAgencyRequestId>
      <messageId>WS-M004</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>LoanCompleted</status>
      <lastChange>2027-02-25T16:00:00Z</lastChange>
    </statusInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

## Annex B (informative) — Missing data and rejected transfer

The examples are alternative outcomes for a well-formed request with no supplier candidate list or additional routing extension. They are distinct from rejection of an unsupported mustUnderstand extension.

| Alternative | Sequence |
|---|---|
| Derive routing data | Request → RequestConfirmation → TransferAccepted → receiving system generates its own rota. |
| Manual processing | Request → RequestConfirmation → TransferAccepted → Notification describing manual intervention → eventual fulfillment or Unfilled. |
| Cannot manage | Request → RequestConfirmation → TransferRejected with explanation → originating system retains management responsibility. |

The following Request is the common starting point of the alternatives. Individual alternatives are separate executions, not successive decisions for the same transfer.

#### B.1 Transfer without target-specific routing information

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <request>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:00:00Z</timestamp>
      <requestingAgencyRequestId>RS-10151</requestingAgencyRequestId>
      <messageId>RS-M101</messageId>
    </header>
    <bibliographicInfo>
      <title>Illustrative monograph</title>
    </bibliographicInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <requestSubType>TransferRequest</requestSubType>
      <serviceType>Loan</serviceType>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyCode>
      <alternateAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </alternateAgencyId>
      <alternateAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </alternateAgencyId>
      <name>The New School Libraries</name>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>
```

#### B.2 Rejected business transfer

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:01:00Z</timestamp>
      <requestingAgencyRequestId>RS-10151</requestingAgencyRequestId>
      <messageId>WS-M101</messageId>
      <inReplyTo>RS-M101</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>TransferRejected</reasonForMessage>
    </messageInfo>
    <humanCommunication>
      <message>A lender selection list is required for us to manage this request; we cannot derive it or accept for manual processing.</message>
    </humanCommunication>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### B.3 Alternative: transfer accepted for manual processing

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:01:00Z</timestamp>
      <requestingAgencyRequestId>RS-10151</requestingAgencyRequestId>
      <supplyingAgencyRequestId>WS-50028</supplyingAgencyRequestId>
      <messageId>WS-M111</messageId>
      <inReplyTo>RS-M101</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>TransferAccepted</reasonForMessage>
    </messageInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### B.4 Manual handling notification following B.3

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-05T14:01:01Z</timestamp>
      <requestingAgencyRequestId>RS-10151</requestingAgencyRequestId>
      <supplyingAgencyRequestId>WS-50028</supplyingAgencyRequestId>
      <messageId>WS-M112</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
    </messageInfo>
    <humanCommunication>
      <message>Management responsibility accepted. Staff must select the lenders before automated routing can proceed.</message>
    </humanCommunication>
  </supplyingAgencyMessage>
</ISO18626Message>
```

## Annex C (informative) — Electronic copy fulfillment

The originating system transfers a copy request, RS-10152. The managing system accepts it as WS-50029. A supplier fulfills the request electronically. The managing system supplies access to the correct document to the originating system through a supported delivery method. The originating system successfully obtains the file and reports Received. It MAY then make the file available to the patron under applicable delivery and rights conditions. It does not report patron download or confer new fulfillment authority.

| Step | Direction | Business message |
|---|---|---|
| 1 | Originating → managing | Request (Copy, TransferRequest) |
| 2 | Managing → originating | TransferAccepted |
| 3 | Actual supplier → managing | CopyCompleted with delivery information |
| 4 | Managing → originating | Notification with aggregate CopyCompleted, actual supplier and delivery information |
| 5 | Originating → managing | Received after successful local retrieval |
| 6 | Originating local action | Patron delivery (not a new ISO fulfillment event) |

Each business message is independently confirmed. The example URLs are fictional and do not grant access to any real document.

#### C.1 Copy transfer

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <request>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-06T14:00:00Z</timestamp>
      <requestingAgencyRequestId>RS-10152</requestingAgencyRequestId>
      <messageId>RS-M201</messageId>
    </header>
    <bibliographicInfo>
      <title>Illustrative article</title>
    </bibliographicInfo>
    <serviceInfo>
      <requestType>New</requestType>
      <requestSubType>TransferRequest</requestSubType>
      <serviceType>Copy</serviceType>
    </serviceInfo>
    <requestingAgencyInfo>
      <requestingAgencyCode>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyCode>
      <alternateAgencyId>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnns</agencyIdValue>
      </alternateAgencyId>
      <alternateAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </alternateAgencyId>
      <name>The New School Libraries</name>
    </requestingAgencyInfo>
  </request>
</ISO18626Message>
```

#### C.2 Transfer acceptance

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-06T14:01:00Z</timestamp>
      <requestingAgencyRequestId>RS-10152</requestingAgencyRequestId>
      <supplyingAgencyRequestId>WS-50029</supplyingAgencyRequestId>
      <messageId>WS-M201</messageId>
      <inReplyTo>RS-M201</inReplyTo>
    </header>
    <messageInfo>
      <reasonForMessage>TransferAccepted</reasonForMessage>
    </messageInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### C.3 Copy fulfillment report

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <supplyingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-06T15:30:00Z</timestamp>
      <requestingAgencyRequestId>RS-10152</requestingAgencyRequestId>
      <supplyingAgencyRequestId>WS-50029</supplyingAgencyRequestId>
      <messageId>WS-M202</messageId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
    </messageInfo>
    <statusInfo>
      <status>CopyCompleted</status>
      <lastChange>2027-01-06T15:30:00Z</lastChange>
    </statusInfo>
    <supplierInfo>
      <supplierCode>
        <agencyIdType>ISIL</agencyIdType>
        <agencyIdValue>US-nnu</agencyIdValue>
      </supplierCode>
      <supplierDescription>NYU Libraries</supplierDescription>
      <address>
        <physicalAddress>
          <line1>Example Library Street</line1>
          <locality>New York</locality>
          <region>NY</region>
          <country>USA</country>
        </physicalAddress>
      </address>
    </supplierInfo>
    <reportedStatusInfo>
      <requestReference>
        <agencyId>
          <agencyIdType>ISIL</agencyIdType>
          <agencyIdValue>US-nnu</agencyIdValue>
        </agencyId>
        <requestId>NYU-20483</requestId>
        <requestIdRole>Supplying</requestIdRole>
      </requestReference>
      <statusInfo>
        <status>CopyCompleted</status>
        <lastChange>2027-01-06T15:30:00Z</lastChange>
      </statusInfo>
    </reportedStatusInfo>
    <deliveryInfo>
      <dateSent>2027-01-06T15:30:00Z</dateSent>
      <URL>https://delivery.example.org/WS-50029</URL>
      <serviceType>Copy</serviceType>
    </deliveryInfo>
  </supplyingAgencyMessage>
</ISO18626Message>
```

#### C.4 Successful receipt of copy

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
  <requestingAgencyMessage>
    <header>
      <supplyingAgencyId>
        <agencyIdType ill:scheme="https://example.org/oclc/identifiers">OCLC</agencyIdType>
        <agencyIdValue>ZMU</agencyIdValue>
      </supplyingAgencyId>
      <requestingAgencyId>
        <agencyIdType ill:scheme="https://example.org/reshare/identifiers">MemberSymbol</agencyIdType>
        <agencyIdValue>TNS</agencyIdValue>
      </requestingAgencyId>
      <timestamp>2027-01-06T15:30:05Z</timestamp>
      <requestingAgencyRequestId>RS-10152</requestingAgencyRequestId>
      <supplyingAgencyRequestId>WS-50029</supplyingAgencyRequestId>
      <messageId>RS-M202</messageId>
      <inReplyTo>WS-M202</inReplyTo>
    </header>
    <action>Received</action>
  </requestingAgencyMessage>
</ISO18626Message>
```

## Annex D (informative) — Outstanding questions for committee review

The following points are intentionally open. No broader remote management framework or active transaction migration is proposed.

1. **System/agency identity and same-institution exchanges.** Can existing namespace-qualified agency identifiers and authenticated endpoint associations unambiguously distinguish all participating systems, including multiple endpoints operated under the same symbol? Is the supplying protocol role on the transfer exchange sufficiently clear without introducing another header role? This draft reuses the existing identity model.
2. **Acceptance and uncertainty.** When is a transfer decision durable, and how is a lost acceptance recovered without starting duplicate supplier selection? What response or inquiry is needed if a receiving system accepts but subsequently cannot create or manage its record? Resolve consistently in the error-handling sprint.
3. **Manual processing.** Is acceptance followed by Notification sufficient, or is a standard machine-readable manual-review indicator needed? This draft intentionally does not introduce a new fulfillment status. Should an originating implementation be able to insist on automatic-only processing? This is a candidate profile or extension requirement, not an agreed core field.
4. **Published target requirements.** Can vendors express their acceptance requirements separately from their automation requirements, including context-dependent mandatory fields and namespace-qualified extensions? How are profiles located, cached and updated? Resolve in the implementer profile sprint.
5. **Status reporting.** The proposed model uses statusInfo for the managing system's aggregate fulfillment result, and reportedStatusInfo for a particular downstream exchange. Does this accurately fit current integrations, or should all reported outcomes be conveyed through reportedStatusInfo? No requirement to expose the complete rota is introduced.
6. **Local action application.** Which implementations can accept Received, ShippedReturn or Notification on transferred transactions? Can local receipt or return be communicated before the managing system's related status notification has arrived? Reconciliation and supported actions should be covered in error handling and implementer profiles.
7. **Rejection and resubmission.** Determine the precise correlation convention for a corrected new transfer attempt after rejection without treating it as an identical retransmission or as a second patron request. Do not automatically transfer responsibility back after an unfilled result.
8. **Actual receipt of electronic material.** Does a local Received notice apply to receipt of a link or license versus successful file retrieval? The proposed semantics follow the applicable electronic fulfillment mechanism and do not imply patron use.

## Annex E (informative) — References and validation scope

- ISO 18626:2017 and ISO 18626:2021, closed code definitions for RequestSubType.
- ISO 18626:2021 implementation guidelines, Guideline 10, Sending a Transfer request: https://illtransactions.org/guidelinesusecases/guidelines/2021/
- ISO 18626:2021 implementation examples, Use Case 24: https://illtransactions.org/guidelinesusecases/usecases/2021/
- ISO 18626:2027 working drafts for broker requirements, shipping and tracking, multivolume, electronic lending, human communication, and common message correlation.

The 2021 guidelines describe request handover but do not define subsequent exchange of the receiving system's identifier or status information. This amendment is intended to supply that limited missing coordination.

The examples have been checked for XML well-formedness. All 16 complete XML examples also passed XSD 1.0 validation against a temporary in-memory version of the baseline schema adding only the two proposed reason values. This is a structural check, not an assertion of deployed-system behavior or vendor acceptance. No cumulative XSD file was changed.
