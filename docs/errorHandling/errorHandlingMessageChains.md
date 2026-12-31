# Error handling — illustrative message envelopes

Working draft, 30 December 2026. All eleven XML envelopes validate against the cumulative error-handling candidate. Alternatives reuse illustrative context; these are not eleven consecutive messages. Example 11 deliberately represents a nonconforming diagnostic extension that the receiver must handle gracefully.

## 1. PALCI acknowledges the original request

The New School can now treat the request as accepted for processing, not fulfilled.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/routing" ill:version="2027">
    <requestConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </requestingAgencyId>
            <timestamp>2027-01-05T10:00:01Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
            <messageStatus>OK</messageStatus>
            <messageId>PALCI-M-101</messageId>
            <inReplyTo>TNS-M-100</inReplyTo>
        </confirmationHeader>
    </requestConfirmation>
</ISO18626Message>
```

## 2. Optional extension warning

Alternative to Example 1: a best-effort extension was unsupported.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/routing" ill:version="2027">
    <requestConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </requestingAgencyId>
            <timestamp>2027-01-05T10:00:01Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
            <messageStatus>WARNING</messageStatus>
            <messageId>PALCI-M-102</messageId>
            <inReplyTo>TNS-M-100</inReplyTo>
        </confirmationHeader>
        <errorData>
            <severity>WARNING</severity>
            <errorType>UnsupportedExtension</errorType>
            <errorCode>UnknownExtension</errorCode>
            <errorPath>/ill:request/ill:extensions/ill:extension[1]/vendor:RoutingInfo</errorPath>
            <helpText>Optional routing metadata was not processed. Request accepted.</helpText>
        </errorData>
    </requestConfirmation>
</ISO18626Message>
```

## 3. Highest severity determines the confirmation

Alternative to Example 1: the operation was not applied; explicit null and mixed severities are represented.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/routing" ill:version="2027">
    <requestConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </requestingAgencyId>
            <timestamp>2027-01-05T10:00:01Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
            <messageStatus>ERROR</messageStatus>
            <messageId>PALCI-M-103</messageId>
            <inReplyTo>TNS-M-100</inReplyTo>
        </confirmationHeader>
        <errorData>
            <severity>ERROR</severity>
            <errorType>MissingRequiredData</errorType>
            <errorCode>RequiredValueMissing</errorCode>
            <errorPath>/ill:request/ill:serviceInfo/ill:serviceType</errorPath>
            <errorValue xsi:nil="true"/>
            <helpText>Supply the required service type.</helpText>
        </errorData>
        <errorData>
            <severity>WARNING</severity>
            <errorType>UnsupportedExtension</errorType>
            <errorCode>UnknownExtension</errorCode>
            <helpText>Optional extension could not be processed.</helpText>
        </errorData>
    </requestConfirmation>
</ISO18626Message>
```

## 4. Reject a late supplier review response

Supersedes the provisional T.5 error envelope in brokerMessageChains.md. Immediate supplier-message confirmation; no new transaction state.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/routing" ill:version="2027">
    <supplyingAgencyMessageConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PENNSTATE</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </requestingAgencyId>
            <timestamp>2027-01-05T10:00:01Z</timestamp>
            <requestingAgencyRequestId>PALCI-OUT-51002</requestingAgencyRequestId>
            <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
            <messageStatus>ERROR</messageStatus>
            <messageId>PALCI-M-500</messageId>
            <inReplyTo>PENN-M-499</inReplyTo>
        </confirmationHeader>
        <errorData>
            <severity>ERROR</severity>
            <errorType>InvalidOperation</errorType>
            <errorCode>ReviewExpired</errorCode>
            <helpText>The review opportunity expired. The late operation was not applied.</helpText>
        </errorData>
    </supplyingAgencyMessageConfirmation>
</ISO18626Message>
```

## 5. Accepted scoped status inquiry cannot be answered

Supersedes provisional S.5. The original inquiry was accepted; the substantive answer reports unavailable information, not an invented status.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/routing" ill:version="2027">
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
            <timestamp>2027-01-05T10:10:00Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
            <messageId>PALCI-M-501</messageId>
            <inReplyTo>TNS-STATUS-500</inReplyTo>
        </header>
        <messageInfo>
            <reasonForMessage>StatusRequestResponse</reasonForMessage>
        </messageInfo>
        <errorData>
            <severity>ERROR</severity>
            <errorType>InvalidReference</errorType>
            <errorCode>ScopeUnavailable</errorCode>
            <helpText>The requested member scope is unavailable under network disclosure policy.</helpText>
        </errorData>
    </supplyingAgencyMessage>
</ISO18626Message>
```

## 6. Transparent broker reports an authorized downstream failure

PALCI originally acknowledged Example 1. The downstream report refers to TNS-M-100, not to an internal IDS message ID. The original OK remains valid. Illustrative supplier identifiers and profile.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/routing" ill:version="2027">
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
            <timestamp>2027-01-05T10:10:00Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
            <messageId>PALCI-M-105</messageId>
            <inReplyTo>TNS-M-100</inReplyTo>
        </header>
        <messageInfo>
            <reasonForMessage>Notification</reasonForMessage>
        </messageInfo>
        <errorData>
            <severity>ERROR</severity>
            <errorType>UnsupportedCapability</errorType>
            <errorCode>MultipleItemRequestUnsupported</errorCode>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/ids/identifier-types">MemberSymbol</agencyIdType>
                <agencyIdValue>ALBANY</agencyIdValue>
            </supplyingAgencyId>
            <supplyingNetworkId>
                <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>IDS</agencyIdValue>
            </supplyingNetworkId>
            <helpText>The identified supplying institution does not support multi-volume requests.</helpText>
            <profileRef>
                <profileId>IDS-ALBANY-ILL</profileId>
                <profileVersion>2027.1</profileVersion>
            </profileRef>
        </errorData>
    </supplyingAgencyMessage>
</ISO18626Message>
```

## 7. New School acknowledges the Notification

Successful processing of Example 6 does not resolve the underlying downstream failure.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/routing" ill:version="2027">
    <supplyingAgencyMessageConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </requestingAgencyId>
            <timestamp>2027-01-05T10:00:01Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
            <messageStatus>OK</messageStatus>
            <messageId>TNS-M-106</messageId>
            <inReplyTo>PALCI-M-105</inReplyTo>
        </confirmationHeader>
    </supplyingAgencyMessageConfirmation>
</ISO18626Message>
```

## 8. Opaque reporting alternative

The external network is disclosed without identifying a participating institution.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/routing" ill:version="2027">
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
            <timestamp>2027-01-05T10:10:00Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
            <messageId>PALCI-M-107</messageId>
            <inReplyTo>TNS-M-100</inReplyTo>
        </header>
        <messageInfo>
            <reasonForMessage>Notification</reasonForMessage>
        </messageInfo>
        <errorData>
            <severity>ERROR</severity>
            <errorType>UnsupportedCapability</errorType>
            <errorCode>MultipleItemRequestUnsupported</errorCode>
            <supplyingNetworkId>
                <agencyIdType ill:scheme="https://example.org/ids/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>IDS</agencyIdValue>
            </supplyingNetworkId>
            <helpText>The external network does not support this request format.</helpText>
        </errorData>
    </supplyingAgencyMessage>
</ISO18626Message>
```

## 9. Requester diagnostic notification

Illustrates that either agency message can carry diagnostics, when appropriate and correlated.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/routing" ill:version="2027">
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
            <timestamp>2027-01-05T10:10:00Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <supplyingAgencyRequestId>PALCI-50001</supplyingAgencyRequestId>
            <messageId>TNS-M-108</messageId>
            <inReplyTo>PALCI-M-105</inReplyTo>
        </header>
        <action>Notification</action>
        <errorData>
            <severity>WARNING</severity>
            <errorType>InvalidDataValue</errorType>
            <errorCode>InvalidValue</errorCode>
            <helpText>The reported value cannot be used for local automation.</helpText>
        </errorData>
    </requestingAgencyMessage>
</ISO18626Message>
```

## 10. Identifier conflict

Illustrative alternative response where the original message identity is recognised but content differs. No duplicate effects are applied.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/routing" ill:version="2027">
    <requestingAgencyMessageConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </requestingAgencyId>
            <timestamp>2027-01-05T10:00:01Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
            <messageStatus>ERROR</messageStatus>
            <messageId>PALCI-M-109</messageId>
            <inReplyTo>TNS-M-108</inReplyTo>
        </confirmationHeader>
        <errorData>
            <severity>ERROR</severity>
            <errorType>MessageIdentifierConflict</errorType>
            <errorCode>DuplicateIdentifierDifferentContent</errorCode>
            <helpText>The sender reused an identifier with different content.</helpText>
        </errorData>
    </requestingAgencyMessageConfirmation>
</ISO18626Message>
```

## 11. Nonconforming diagnostic extension received

Structurally valid, intentionally nonconforming sender example: receiver SHALL skip the extension, retain the underlying valid confirmation, and never generate a confirmation of a confirmation.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/routing" ill:version="2027">
    <requestConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </requestingAgencyId>
            <timestamp>2027-01-05T10:00:01Z</timestamp>
            <requestingAgencyRequestId>TNS-ILL-10001</requestingAgencyRequestId>
            <timestampReceived>2027-01-05T10:00:00Z</timestampReceived>
            <messageStatus>WARNING</messageStatus>
            <messageId>PALCI-M-110</messageId>
            <inReplyTo>TNS-M-100</inReplyTo>
        </confirmationHeader>
        <errorData>
            <severity>WARNING</severity>
            <errorType>UnsupportedExtension</errorType>
            <errorCode>UnknownExtension</errorCode>
            <helpText>The optional extension was not processed.</helpText>
            <extensions>
                <extension>
                    <processingLevel>mustUnderstand</processingLevel>
                    <extensionVersion>1</extensionVersion>
                    <vendor:ExtraDiagnostic/>
                </extension>
            </extensions>
        </errorData>
    </requestConfirmation>
</ISO18626Message>
```
