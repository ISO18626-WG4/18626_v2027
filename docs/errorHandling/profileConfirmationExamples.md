# Consolidated ISO 18626:2027 — profile confirmation examples

Candidate integration examples; the shared implementerProfileConfirmation is a proposed reconciliation, not a previously ratified new message. These six confirmations refer to the existing profile examples or illustrative alternatives. Error and warning alternatives are not consecutive messages. No transaction identifier or confirmation of a confirmation is introduced.

## 1. Profile request accepted

The request was accepted; availability of a profile is not asserted by the confirmation.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/profile" ill:version="2027">
    <implementerProfileConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnu</agencyIdValue>
            </requestingAgencyId>
            <requestingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </requestingNetworkId>
            <supplyingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingNetworkId>
            <timestamp>2027-01-01T15:00:30Z</timestamp>
            <timestampReceived>2027-01-01T15:00:02Z</timestampReceived>
            <messageStatus>OK</messageStatus>
            <messageId>profile-ok-1</messageId>
            <inReplyTo>profile-example-1-request</inReplyTo>
        </confirmationHeader>
    </implementerProfileConfirmation>
</ISO18626Message>
```

## 2. Profile response accepted

The received complete profile was processed. The response is not an ILL transaction.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/profile" ill:version="2027">
    <implementerProfileConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnu</agencyIdValue>
            </requestingAgencyId>
            <requestingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </requestingNetworkId>
            <supplyingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingNetworkId>
            <timestamp>2027-01-01T15:00:30Z</timestamp>
            <timestampReceived>2027-01-01T15:00:03Z</timestampReceived>
            <messageStatus>OK</messageStatus>
            <messageId>profile-ok-2</messageId>
            <inReplyTo>profile-example-1-response</inReplyTo>
        </confirmationHeader>
    </implementerProfileConfirmation>
</ISO18626Message>
```

## 3. Unavailable profile response accepted

An unavailable scope is a discovery result, not a failed protocol operation.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/profile" ill:version="2027">
    <implementerProfileConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnu</agencyIdValue>
            </requestingAgencyId>
            <requestingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </requestingNetworkId>
            <supplyingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingNetworkId>
            <timestamp>2027-01-01T15:00:30Z</timestamp>
            <timestampReceived>2027-01-01T15:00:09Z</timestampReceived>
            <messageStatus>OK</messageStatus>
            <messageId>profile-unavailable-ok</messageId>
            <inReplyTo>profile-example-4-response</inReplyTo>
        </confirmationHeader>
    </implementerProfileConfirmation>
</ISO18626Message>
```

## 4. Authorized disclosure of a profile-request rejection

No profile request is applied for the rejected scope. Security boundary failures may instead be transport-only.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/profile" ill:version="2027">
    <implementerProfileConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnu</agencyIdValue>
            </requestingAgencyId>
            <requestingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </requestingNetworkId>
            <supplyingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingNetworkId>
            <timestamp>2027-01-01T15:00:30Z</timestamp>
            <timestampReceived>2027-01-01T15:00:02Z</timestampReceived>
            <messageStatus>ERROR</messageStatus>
            <messageId>profile-error-1</messageId>
            <inReplyTo>profile-example-1-request</inReplyTo>
        </confirmationHeader>
        <errorData>
            <severity>ERROR</severity>
            <errorType>AuthorizationFailure</errorType>
            <errorCode>UnauthorizedOperation</errorCode>
            <helpText>The authenticated requester is not authorized for this profile scope.</helpText>
        </errorData>
    </implementerProfileConfirmation>
</ISO18626Message>
```

## 5. Profile response accepted with a warning

The diagnostic may refer to the applicable profile; the original response was accepted.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/profile" ill:version="2027">
    <implementerProfileConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnu</agencyIdValue>
            </requestingAgencyId>
            <requestingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </requestingNetworkId>
            <supplyingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingNetworkId>
            <timestamp>2027-01-01T15:00:30Z</timestamp>
            <timestampReceived>2027-01-01T15:00:03Z</timestampReceived>
            <messageStatus>WARNING</messageStatus>
            <messageId>profile-warning-1</messageId>
            <inReplyTo>profile-example-1-response</inReplyTo>
        </confirmationHeader>
        <errorData>
            <severity>WARNING</severity>
            <errorType>UnsupportedExtension</errorType>
            <errorCode>UnknownExtension</errorCode>
            <errorPath>/ill:implementerProfileResponse/ill:extensions/ill:extension[1]/vendor:SupplementaryMetadata</errorPath>
            <helpText>Optional extension content could not be processed; the profile was accepted.</helpText>
            <profileRef>
                <profileId>TNS-member</profileId>
                <profileVersion>1</profileVersion>
            </profileRef>
        </errorData>
    </implementerProfileConfirmation>
</ISO18626Message>
```

## 6. Profile response rejected

A recognised invalid capability reference prevents successful acceptance of this profile; no new ILL status.

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626" xmlns:ill="http://illtransactions.org/2027/iso18626" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:vendor="https://example.org/extensions/profile" ill:version="2027">
    <implementerProfileConfirmation>
        <confirmationHeader>
            <supplyingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnu</agencyIdValue>
            </requestingAgencyId>
            <requestingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </requestingNetworkId>
            <supplyingNetworkId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
            </supplyingNetworkId>
            <timestamp>2027-01-01T15:00:30Z</timestamp>
            <timestampReceived>2027-01-01T15:00:03Z</timestampReceived>
            <messageStatus>ERROR</messageStatus>
            <messageId>profile-error-2</messageId>
            <inReplyTo>profile-example-1-response</inReplyTo>
        </confirmationHeader>
        <errorData>
            <severity>ERROR</severity>
            <errorType>InvalidReference</errorType>
            <errorCode>UnknownReference</errorCode>
            <errorPath>/ill:implementerProfileResponse/ill:implementerProfile/ill:ebookCapabilities/ill:deliveryChannelRef</errorPath>
            <helpText>A profile delivery channel reference does not resolve.</helpText>
            <profileRef>
                <profileId>TNS-member</profileId>
                <profileVersion>1</profileVersion>
            </profileRef>
        </errorData>
    </implementerProfileConfirmation>
</ISO18626Message>
```
