# Human communication

**ISO 18626:2027 — Draft v0.1, 30 December 2026**  
**Schema candidate:** `ISO-18626-2027-humanCommunication.xsd`.  
**Status:** Proposed normative text for committee review.

## 1 Scope

Human communication enables the requesting agency and supplying agency to exchange human-directed correspondence in the context of an existing transaction. It does not introduce a new core message, action, reason for message, fulfillment status or financial status.

The Requesting Agency Message with action Notification and the Supplying Agency Message with reasonForMessage Notification MAY contain humanCommunication. The existing note and extensions elements retain their meanings. Implementations MAY communicate general information without humanCommunication.

## 2 Structure

| Element | Occurrence | Description |
|---|---|---|
| humanCommunication | Optional | Human-directed correspondence within an agency message. |
| subject | Optional | Subject of the correspondence. |
| message | Mandatory | Plain-text content intended for a human recipient. |
| language | Optional | Language of the correspondence, expressed as a BCP 47 language tag. |

humanCommunication SHALL contain a nonblank message. No additional message identifier, threading mechanism, read receipt, priority, staff identifier or attachment mechanism is introduced.

In the Requesting Agency Message, humanCommunication follows note, where present. In the Supplying Agency Message, humanCommunication follows messageInfo. Both use the same type_humanCommunication structure.

## 3 Character repertoire and encoding

The subject and message elements SHALL support the Universal Coded Character Set defined by ISO/IEC 10646, subject to the permitted character repertoire of the XML version used by the protocol. Implementations SHALL support UTF-8, including supplementary-plane characters such as emoji, and text in non-Latin scripts.

Text SHALL be treated as plain text. Line breaks SHALL be supported. HTML or other markup SHALL NOT be interpreted as executable or rendered markup. XML escaping and XML-defined line-ending normalization remain applicable.

Where language is present, it SHALL identify the language of the correspondence using a BCP 47 language tag. The XML Schema xs:language datatype establishes lexical constraints; validity of language tags is an application-level requirement.

## 4 Transaction semantics and routing

humanCommunication SHALL be used with Notification. Sending or receiving humanCommunication SHALL NOT of itself modify fulfillment status, financial status, an outstanding condition set, an accepted agreement, a due date or other transaction terms.

A communication requesting a business action SHALL NOT substitute for the corresponding standardized action, response or status transition. For example, a request for renewal expressed in message text does not constitute a Renew action.

The Supplying Agency Message MAY omit statusInfo when no fulfillment status is asserted and no applicable workflow requires it. If statusInfo is included, the established statusInfo requirements apply. Protocol confirmations acknowledge messages under the applicable confirmation requirements; they do not establish that a human has read or acted upon the correspondence.

The existing scope structure MAY identify the intended recipient institution or network. Intermediaries SHALL observe the applicable identity, routing, disclosure and authorization rules. They SHALL preserve the conveyed human correspondence when relaying it to an authorized recipient. scope SHALL NOT establish a new transaction or modify the protocol parties.

## 5 Extensions

Notification MAY convey community-defined structured information through the existing extensions mechanism, whether or not humanCommunication is present. Namespace-qualified extension payloads, extensionVersion and processingLevel retain their existing semantics.

Extensions SHALL NOT be used to circumvent existing standardized actions, status transitions, negotiation or financial procedures. Human communication does not define additional extension processing rules or additional communication models.

## 6 Validation and compatibility

Existing Notifications, including those using note or extensions alone, remain valid. The schema permits humanCommunication in both agency messages as an optional singleton. Implementations SHALL enforce its use with Notification, nonblank message content, valid language tags and the transaction semantics specified in this amendment. The XSD does not enforce action-dependent rules or behavior across messages.

## Annex A (informative) — Examples

### A.1 Requesting agency to supplying agency

The New School sends correspondence on an existing direct transaction. The communication does not constitute a fulfillment action.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626"
                 xmlns:ill="http://illtransactions.org/2013/iso18626"
                 ill:version="2027">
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
      <timestamp>2027-01-05T15:00:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-20001</supplyingAgencyRequestId>
    </header>
    <action>Notification</action>
    <humanCommunication>
      <subject>Return of oversized material</subject>
      <message>We have located a suitable shipping container.
Thank you for your patience! 😊</message>
      <language>en</language>
    </humanCommunication>
  </requestingAgencyMessage>
</ISO18626Message>
```

### A.2 Supplying agency to requesting agency

The supplier communicates a human response and a separate illustrative extension. No fulfillment status is asserted.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2013/iso18626"
                 xmlns:ill="http://illtransactions.org/2013/iso18626"
                 xmlns:local="https://example.org/ill/communication"
                 ill:version="2027">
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
      <timestamp>2027-01-05T15:10:00Z</timestamp>
      <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
      <supplyingAgencyRequestId>NYU-ILL-20001</supplyingAgencyRequestId>
    </header>
    <messageInfo>
      <reasonForMessage>Notification</reasonForMessage>
    </messageInfo>
    <humanCommunication>
      <message>ありがとう！📚</message>
      <language>ja</language>
    </humanCommunication>
    <extensions>
      <extension>
        <processingLevel>bestEffort</processingLevel>
        <extensionVersion>1.0</extensionVersion>
        <local:communicationCategory>Courtesy</local:communicationCategory>
      </extension>
    </extensions>
  </supplyingAgencyMessage>
</ISO18626Message>
```

The local:communicationCategory element is hypothetical and is not defined by this standard. The examples use illustrative transaction identifiers.
