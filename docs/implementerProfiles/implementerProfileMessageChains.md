# Implementer profile message chains

**ISO 18626:2027 — Informative examples, 30 December 2026**

These examples accompany [implementerProfile.md](implementerProfile.md). They are proposed XML, not validated instances of the current core XSD. The capabilities, endpoints, security metadata, retention periods and policies are fictional test data; these examples do not assert actual operational capabilities or policies of Alma, Rapido, OCLC, PALCI, NYU or The New School. The institutional identifiers are used as illustrations. Scheme URIs under example.org are placeholders, not registered schemes. All messages are independent of an ILL transaction.

## 1. Institution within a network

NYU retrieves the applicable profile of The New School within PALCI. The example includes all four ordinary workflow profiles, outgoing transfer, print and electronic loan channels, PDF copies, financial support, retention, bibliographic matching, conversion, Undo and extensions. Renewal and recall apply to the print-loan channel only; linked retry is advertised in two directions but conditional conversion is not. The absence of lending ebook support is intentional.

### Profile request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileRequest>
        <header>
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
            <timestamp>2027-01-01T15:00:02Z</timestamp>
            <messageId>profile-example-1-request</messageId>
        </header>
    </implementerProfileRequest>
</ISO18626Message>
```

### Profile response

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileResponse>
        <header>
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
            <timestamp>2027-01-01T15:00:03Z</timestamp>
            <messageId>profile-example-1-response</messageId>
            <inReplyTo>profile-example-1-request</inReplyTo>
        </header>
        <implementerProfile>
            <profileInfo>
                <profileId>TNS-member</profileId>
                <profileVersion>1</profileVersion>
                <lastUpdated>2027-01-01</lastUpdated>
            </profileInfo>
            <agencyInfo>
                <agencyId>
                    <agencyIdType>ISIL</agencyIdType>
                    <agencyIdValue>US-nnns</agencyIdValue>
                </agencyId>
                <networkId>
                    <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                    <agencyIdValue>PALCI</agencyIdValue>
                </networkId>
                <alternateAgencyId>
                    <agencyIdType ill:scheme="https://example.org/palci/identifier-types">MemberSymbol</agencyIdType>
                    <agencyIdValue>TNS</agencyIdValue>
                </alternateAgencyId>
                <alternateAgencyId>
                    <agencyIdType ill:scheme="https://example.org/oclc/identifier-types">OCLC</agencyIdType>
                    <agencyIdValue>ZMU</agencyIdValue>
                </alternateAgencyId>
                <name>The New School Libraries</name>
                <physicalAddress>
                    <line1>63 Fifth Avenue</line1>
                    <locality>New York</locality>
                    <postalCode>10003</postalCode>
                    <region>NY</region>
                    <country>US</country>
                    <name>The New School Libraries</name>
                </physicalAddress>
            </agencyInfo>
            <implementationInfo>
                <softwareName>Alma</softwareName>
                <vendor>Ex Libris</vendor>
                <protocolVersion>2021</protocolVersion>
                <protocolVersion>2027</protocolVersion>
                <endpoint>https://example.org/tns/iso18626</endpoint>
            </implementationInfo>
            <authenticationInfo>
                <sendingModel>OAuth2</sendingModel>
                <sendingModel>PKI</sendingModel>
                <receivingModel>OAuth2</receivingModel>
                <oauthInfo>
                    <grantType>client_credentials</grantType>
                    <clientAuthenticationMethod>private_key_jwt</clientAuthenticationMethod>
                    <tokenType>Bearer</tokenType>
                    <issuerMetadataURL>https://example.org/auth/.well-known/oauth-authorization-server</issuerMetadataURL>
                    <resourceMetadataURL>https://example.org/tns/.well-known/oauth-protected-resource</resourceMetadataURL>
                    <audience>https://example.org/tns/iso18626</audience>
                    <expectedTokenLifetime>PT5M</expectedTokenLifetime>
                </oauthInfo>
                <pkiInfo>
                    <trustArrangement>Distributed</trustArrangement>
                    <credentialFormat>X509</credentialFormat>
                    <signatureAlgorithm>rsa-pss-sha512</signatureAlgorithm>
                </pkiInfo>
            </authenticationInfo>
            <borrowingCapabilities>
                <copy>
                    <cancellation>Supported</cancellation>
                    <conditionalNegotiation>Supported</conditionalNegotiation>
                    <humanCommunication>Supported</humanCommunication>
                    <correctedDelivery>Supported</correctedDelivery>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                    <copyrightComplianceSupported>US-CCG</copyrightComplianceSupported>
                    <copyrightComplianceSupported>US-CCL</copyrightComplianceSupported>
                </copy>
                <loan>
                    <cancellation>Supported</cancellation>
                    <conditionalNegotiation>Supported</conditionalNegotiation>
                    <humanCommunication>Supported</humanCommunication>
                    <willSupply>SupportedNotNormallyUsed</willSupply>
                    <renewal ill:deliveryChannelRef="print-loan">Supported</renewal>
                    <recall ill:deliveryChannelRef="print-loan">Supported</recall>
                    <multiVolume ill:deliveryChannelRef="print-loan">Supported</multiVolume>
                    <received ill:deliveryChannelRef="print-loan">Supported</received>
                    <shippedReturn ill:deliveryChannelRef="print-loan">Supported</shippedReturn>
                    <lost ill:deliveryChannelRef="print-loan">Supported</lost>
                    <found ill:deliveryChannelRef="print-loan">Supported</found>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                </loan>
            </borrowingCapabilities>
            <lendingCapabilities>
                <copy>
                    <cancellation>Supported</cancellation>
                    <conditionalNegotiation>Supported</conditionalNegotiation>
                    <humanCommunication>Supported</humanCommunication>
                    <correctedDelivery>Supported</correctedDelivery>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                    <copyrightComplianceSupported>US-CCG</copyrightComplianceSupported>
                    <copyrightComplianceSupported>US-CCL</copyrightComplianceSupported>
                </copy>
                <loan>
                    <cancellation>Supported</cancellation>
                    <willSupply>Supported</willSupply>
                    <renewal>Supported</renewal>
                    <recall>Supported</recall>
                    <shippedForward>Supported</shippedForward>
                    <received>Supported</received>
                    <shippedReturn>Supported</shippedReturn>
                    <conditionalNegotiation>Supported</conditionalNegotiation>
                    <multiVolume>Supported</multiVolume>
                    <partialFulfillment>Supported</partialFulfillment>
                    <partialReturn>Supported</partialReturn>
                    <lost>Supported</lost>
                    <declaredLost>Supported</declaredLost>
                    <damaged>Supported</damaged>
                    <found>Supported</found>
                    <claimReturned>Supported</claimReturned>
                    <humanCommunication>Supported</humanCommunication>
                    <undo>Supported</undo>
                    <financialReconciliation>Supported</financialReconciliation>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                </loan>
            </lendingCapabilities>
            <transferCapabilities>
                <outgoingTransfer>
                    <serviceTypeSupported>Copy</serviceTypeSupported>
                    <serviceTypeSupported>Loan</serviceTypeSupported>
                    <originatingActionSupported>Received</originatingActionSupported>
                    <originatingActionSupported>ShippedReturn</originatingActionSupported>
                    <originatingActionSupported>Notification</originatingActionSupported>
                </outgoingTransfer>
            </transferCapabilities>
            <bibliographicCapabilities>
                <workflowRef>BorrowingCopy</workflowRef>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingCopy</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <workflowRef>TransferRequest</workflowRef>
                <bibliographicRecordIdentifierCode>OCLC</bibliographicRecordIdentifierCode>
                <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
                <bibliographicItemIdentifierCode>ISSN</bibliographicItemIdentifierCode>
                <bibliographicItemIdentifierCode>DOI</bibliographicItemIdentifierCode>
                <localBibliographicIdentifiers>Supported</localBibliographicIdentifiers>
                <bibliographicMetadataMatching>Supported</bibliographicMetadataMatching>
                <bibliographicMatchInfo>
                    <matchingAlgorithm>https://example.org/match/title-author-date/v1</matchingAlgorithm>
                </bibliographicMatchInfo>
                <linkedDataIdentifierSupported ill:scheme="https://example.org/linked-data-types">BIBFRAME-Instance</linkedDataIdentifierSupported>
            </bibliographicCapabilities>
            <deliveryCapabilities>
                <deliveryChannel>
                    <channelId>pdf-copy</channelId>
                    <workflowRef>BorrowingCopy</workflowRef>
                    <workflowRef>LendingCopy</workflowRef>
                    <deliveryMethodSupported>URL</deliveryMethodSupported>
                    <publicationTypeSupported>Article</publicationTypeSupported>
                    <publicationTypeSupported>Chapter</publicationTypeSupported>
                    <itemFormatSupported>PDF</itemFormatSupported>
                    <downloadMethodSupported ill:scheme="https://example.org/download-methods/1">HTTPS</downloadMethodSupported>
                    <mimeTypeSupported>application/pdf</mimeTypeSupported>
                </deliveryChannel>
                <deliveryChannel>
                    <channelId>print-loan</channelId>
                    <workflowRef>BorrowingLoan</workflowRef>
                    <workflowRef>LendingLoan</workflowRef>
                    <deliveryMethodSupported>Courier</deliveryMethodSupported>
                    <publicationTypeSupported>Book</publicationTypeSupported>
                    <itemFormatSupported>Printed</itemFormatSupported>
                </deliveryChannel>
                <deliveryChannel>
                    <channelId>ebook-loan</channelId>
                    <workflowRef>BorrowingLoan</workflowRef>
                    <deliveryMethodSupported>URL</deliveryMethodSupported>
                    <publicationTypeSupported>EBook</publicationTypeSupported>
                    <itemFormatSupported>EPUB</itemFormatSupported>
                    <downloadMethodSupported ill:scheme="https://example.org/download-methods/1">HTTPS</downloadMethodSupported>
                    <mimeTypeSupported>application/epub+zip</mimeTypeSupported>
                    <mimeTypeSupported>application/vnd.readium.lcp.license.v1.0+json</mimeTypeSupported>
                </deliveryChannel>
            </deliveryCapabilities>
            <ebookCapabilities>
                <workflowRef>BorrowingLoan</workflowRef>
                <deliveryChannelRef>ebook-loan</deliveryChannelRef>
                <protectedEbooks>Supported</protectedEbooks>
                <unprotectedEbooks>Supported</unprotectedEbooks>
                <drmSupported ill:scheme="https://example.org/drm/1">ReadiumLCP</drmSupported>
                <accessCredentialSupported>Supported</accessCredentialSupported>
                <printingLimitSupported>Supported</printingLimitSupported>
                <copyingLimitSupported>Supported</copyingLimitSupported>
                <earlyReturnSupported>Supported</earlyReturnSupported>
            </ebookCapabilities>
            <shippingCapabilities>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <deliveryChannelRef>print-loan</deliveryChannelRef>
                <trackingNumber>Supported</trackingNumber>
                <multiplePackages>Supported</multiplePackages>
                <alternateDeliveryAddress>Supported</alternateDeliveryAddress>
                <returnMethodSupported>Courier</returnMethodSupported>
                <returnMethodSupported>Mail</returnMethodSupported>
            </shippingCapabilities>
            <financialCapabilities>
                <workflowRef>BorrowingCopy</workflowRef>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingCopy</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <currencySupported>USD</currencySupported>
                <billingMethodSupported>Invoice</billingMethodSupported>
                <paymentMethodSupported>IFM</paymentMethodSupported>
                <financialAdjustments>Supported</financialAdjustments>
                <waivers>Supported</waivers>
            </financialCapabilities>
            <patronCapabilities>
                <workflowRef>BorrowingCopy</workflowRef>
                <workflowRef>LendingCopy</workflowRef>
                <deliveryChannelRef>pdf-copy</deliveryChannelRef>
                <supportedPatronModel>Institutional</supportedPatronModel>
            </patronCapabilities>
            <patronCapabilities>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <deliveryChannelRef>print-loan</deliveryChannelRef>
                <supportedPatronModel>Institutional</supportedPatronModel>
            </patronCapabilities>
            <patronCapabilities>
                <workflowRef>BorrowingLoan</workflowRef>
                <deliveryChannelRef>ebook-loan</deliveryChannelRef>
                <supportedPatronModel>Pseudonymous</supportedPatronModel>
                <supportedPatronElement>patronId</supportedPatronElement>
                <prohibitedPatronElement>surname</prohibitedPatronElement>
                <prohibitedPatronElement>givenName</prohibitedPatronElement>
                <dataRetentionSchedule>
                    <dataCategory>PatronIdentifier</dataCategory>
                    <retentionTrigger>TransactionCompleted</retentionTrigger>
                    <retentionPeriod>P30D</retentionPeriod>
                    <disposition>Delete</disposition>
                </dataRetentionSchedule>
                <dataRetentionSchedule>
                    <dataCategory>PatronTransactionAssociation</dataCategory>
                    <retentionTrigger>TransactionCompleted</retentionTrigger>
                    <retentionPeriod>P30D</retentionPeriod>
                    <disposition>Anonymize</disposition>
                </dataRetentionSchedule>
            </patronCapabilities>
            <dataRetentionSchedule>
                <dataCategory>ClosedTransaction</dataCategory>
                <retentionTrigger>TransactionCompleted</retentionTrigger>
                <retentionPeriod>P12M</retentionPeriod>
                <disposition>Delete</disposition>
            </dataRetentionSchedule>
            <conversionCapabilities>
                <conversion>
                    <workflowRef>BorrowingCopy</workflowRef>
                    <deliveryChannelRef>pdf-copy</deliveryChannelRef>
                    <targetServiceType>Loan</targetServiceType>
                    <targetPublicationType>Book</targetPublicationType>
                    <targetItemFormat>Printed</targetItemFormat>
                    <linkedRetry>Supported</linkedRetry>
                </conversion>
                <conversion>
                    <workflowRef>BorrowingLoan</workflowRef>
                    <deliveryChannelRef>print-loan</deliveryChannelRef>
                    <targetServiceType>Copy</targetServiceType>
                    <targetPublicationType>Chapter</targetPublicationType>
                    <targetItemFormat>PDF</targetItemFormat>
                    <linkedRetry>Supported</linkedRetry>
                </conversion>
            </conversionCapabilities>
            <undoCapabilities>
                <workflowRef>LendingLoan</workflowRef>
                <deliveryChannelRef>print-loan</deliveryChannelRef>
                <undoEventSupported>LoanDispatch</undoEventSupported>
            </undoCapabilities>
            <openCodesSupported>
                <codeList>
                    <name>LoanCondition</name>
                    <workflowRef>BorrowingLoan</workflowRef>
                    <workflowRef>LendingLoan</workflowRef>
                    <supportedValue>LibraryUseOnly</supportedValue>
                    <supportedValue>NoRenewal</supportedValue>
                    <supportedValue>ShipSeparately</supportedValue>
                </codeList>
            </openCodesSupported>
            <extensionsSupported>
                <namespace>https://example.org/extensions/local-locate</namespace>
                <rootElement>localLocate</rootElement>
                <extensionVersion>1</extensionVersion>
                <messageContext>Request</messageContext>
                <workflowRef>LendingLoan</workflowRef>
            </extensionsSupported>
            <deflectionPolicies>
                <deflectionPolicy>
                    <workflowRef>LendingLoan</workflowRef>
                    <publicationType>Book</publicationType>
                    <note>Illustrative policy: rare and unique material excluded from ordinary loan.</note>
                </deflectionPolicy>
            </deflectionPolicies>
        </implementerProfile>
    </implementerProfileResponse>
</ISO18626Message>
```

## 2. The same institution, direct exchange

NYU requests a profile without a network identifier. In this hypothetical direct scope, The New School offers only lending copies. The same endpoint serves both profiles, but the member-in-PALCI profile does not carry over. The differing profiles illustrate configuration scope rather than actual New School policy.

### Profile request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileRequest>
        <header>
            <supplyingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnu</agencyIdValue>
            </requestingAgencyId>
            <timestamp>2027-01-01T15:00:04Z</timestamp>
            <messageId>profile-example-2-request</messageId>
        </header>
    </implementerProfileRequest>
</ISO18626Message>
```

### Profile response

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileResponse>
        <header>
            <supplyingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnns</agencyIdValue>
            </supplyingAgencyId>
            <requestingAgencyId>
                <agencyIdType>ISIL</agencyIdType>
                <agencyIdValue>US-nnu</agencyIdValue>
            </requestingAgencyId>
            <timestamp>2027-01-01T15:00:05Z</timestamp>
            <messageId>profile-example-2-response</messageId>
            <inReplyTo>profile-example-2-request</inReplyTo>
        </header>
        <implementerProfile>
            <profileInfo>
                <profileId>TNS-direct</profileId>
                <profileVersion>1</profileVersion>
                <lastUpdated>2027-01-01</lastUpdated>
            </profileInfo>
            <agencyInfo>
                <agencyId>
                    <agencyIdType>ISIL</agencyIdType>
                    <agencyIdValue>US-nnns</agencyIdValue>
                </agencyId>
                <name>The New School Libraries</name>
                <physicalAddress>
                    <line1>63 Fifth Avenue</line1>
                    <locality>New York</locality>
                    <postalCode>10003</postalCode>
                    <region>NY</region>
                    <country>US</country>
                    <name>The New School Libraries</name>
                </physicalAddress>
            </agencyInfo>
            <implementationInfo>
                <softwareName>Alma</softwareName>
                <vendor>Ex Libris</vendor>
                <protocolVersion>2021</protocolVersion>
                <protocolVersion>2027</protocolVersion>
                <endpoint>https://example.org/tns/iso18626</endpoint>
            </implementationInfo>
            <authenticationInfo>
                <sendingModel>OAuth2</sendingModel>
                <sendingModel>PKI</sendingModel>
                <receivingModel>OAuth2</receivingModel>
                <oauthInfo>
                    <grantType>client_credentials</grantType>
                    <clientAuthenticationMethod>private_key_jwt</clientAuthenticationMethod>
                    <tokenType>Bearer</tokenType>
                    <issuerMetadataURL>https://example.org/auth/.well-known/oauth-authorization-server</issuerMetadataURL>
                    <resourceMetadataURL>https://example.org/tns/.well-known/oauth-protected-resource</resourceMetadataURL>
                    <audience>https://example.org/tns/iso18626</audience>
                    <expectedTokenLifetime>PT5M</expectedTokenLifetime>
                </oauthInfo>
                <pkiInfo>
                    <trustArrangement>Distributed</trustArrangement>
                    <credentialFormat>X509</credentialFormat>
                    <signatureAlgorithm>rsa-pss-sha512</signatureAlgorithm>
                </pkiInfo>
            </authenticationInfo>
            <lendingCapabilities>
                <copy>
                    <cancellation>Supported</cancellation>
                    <humanCommunication>Supported</humanCommunication>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                    <copyrightComplianceSupported>US-CCG</copyrightComplianceSupported>
                    <copyrightComplianceSupported>US-CCL</copyrightComplianceSupported>
                </copy>
            </lendingCapabilities>
            <bibliographicCapabilities>
                <workflowRef>LendingCopy</workflowRef>
                <bibliographicRecordIdentifierCode>OCLC</bibliographicRecordIdentifierCode>
                <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
                <bibliographicItemIdentifierCode>ISSN</bibliographicItemIdentifierCode>
                <bibliographicItemIdentifierCode>DOI</bibliographicItemIdentifierCode>
                <localBibliographicIdentifiers>Supported</localBibliographicIdentifiers>
                <bibliographicMetadataMatching>Supported</bibliographicMetadataMatching>
                <bibliographicMatchInfo>
                    <matchingAlgorithm>https://example.org/match/title-author-date/v1</matchingAlgorithm>
                </bibliographicMatchInfo>
                <linkedDataIdentifierSupported ill:scheme="https://example.org/linked-data-types">BIBFRAME-Instance</linkedDataIdentifierSupported>
            </bibliographicCapabilities>
            <deliveryCapabilities>
                <deliveryChannel>
                    <channelId>direct-copy</channelId>
                    <workflowRef>LendingCopy</workflowRef>
                    <deliveryMethodSupported>URL</deliveryMethodSupported>
                    <publicationTypeSupported>Article</publicationTypeSupported>
                    <publicationTypeSupported>Chapter</publicationTypeSupported>
                    <itemFormatSupported>PDF</itemFormatSupported>
                    <downloadMethodSupported ill:scheme="https://example.org/download-methods/1">HTTPS</downloadMethodSupported>
                    <mimeTypeSupported>application/pdf</mimeTypeSupported>
                </deliveryChannel>
            </deliveryCapabilities>
            <financialCapabilities>
                <workflowRef>LendingCopy</workflowRef>
                <currencySupported>USD</currencySupported>
                <billingMethodSupported>Invoice</billingMethodSupported>
                <paymentMethodSupported>IFM</paymentMethodSupported>
            </financialCapabilities>
            <patronCapabilities>
                <workflowRef>LendingCopy</workflowRef>
                <deliveryChannelRef>direct-copy</deliveryChannelRef>
                <supportedPatronModel>Institutional</supportedPatronModel>
            </patronCapabilities>
        </implementerProfile>
    </implementerProfileResponse>
</ISO18626Message>
```

## 3. Network-level profile

NYU addresses the network itself. The response describes a hypothetical loan service offered by the broker with transparent review and reported status information. It also accepts incoming loan transfers; a fictional network extension supplies candidate symbols for automation, otherwise manual review is available. Physical address details are supplied in individual transactions for the actual supplier. This is not a directory of individual members or a claim that every member has identical capabilities.

### Profile request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileRequest>
        <header>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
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
            <timestamp>2027-01-01T15:00:06Z</timestamp>
            <messageId>profile-example-3-request</messageId>
        </header>
    </implementerProfileRequest>
</ISO18626Message>
```

### Profile response

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileResponse>
        <header>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>PALCI</agencyIdValue>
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
            <timestamp>2027-01-01T15:00:07Z</timestamp>
            <messageId>profile-example-3-response</messageId>
            <inReplyTo>profile-example-3-request</inReplyTo>
        </header>
        <implementerProfile>
            <profileInfo>
                <profileId>PALCI-network</profileId>
                <profileVersion>1</profileVersion>
                <lastUpdated>2027-01-01</lastUpdated>
            </profileInfo>
            <agencyInfo>
                <agencyId>
                    <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                    <agencyIdValue>PALCI</agencyIdValue>
                </agencyId>
                <networkId>
                    <agencyIdType ill:scheme="https://example.org/palci/identifier-types">NetworkSymbol</agencyIdType>
                    <agencyIdValue>PALCI</agencyIdValue>
                </networkId>
                <name>PALCI (illustrative broker profile)</name>
                <email>ill-network@example.org</email>
            </agencyInfo>
            <implementationInfo>
                <softwareName>CrossLink</softwareName>
                <protocolVersion>2021</protocolVersion>
                <protocolVersion>2027</protocolVersion>
                <endpoint>https://example.org/palci/iso18626</endpoint>
            </implementationInfo>
            <authenticationInfo>
                <sendingModel>OAuth2</sendingModel>
                <sendingModel>PKI</sendingModel>
                <receivingModel>OAuth2</receivingModel>
                <oauthInfo>
                    <grantType>client_credentials</grantType>
                    <clientAuthenticationMethod>private_key_jwt</clientAuthenticationMethod>
                    <tokenType>Bearer</tokenType>
                    <issuerMetadataURL>https://example.org/auth/.well-known/oauth-authorization-server</issuerMetadataURL>
                    <resourceMetadataURL>https://example.org/palci/.well-known/oauth-protected-resource</resourceMetadataURL>
                    <audience>https://example.org/palci/iso18626</audience>
                    <expectedTokenLifetime>PT5M</expectedTokenLifetime>
                </oauthInfo>
                <pkiInfo>
                    <trustArrangement>Distributed</trustArrangement>
                    <credentialFormat>X509</credentialFormat>
                    <signatureAlgorithm>rsa-pss-sha512</signatureAlgorithm>
                </pkiInfo>
            </authenticationInfo>
            <lendingCapabilities>
                <loan>
                    <cancellation>Supported</cancellation>
                    <willSupply>Supported</willSupply>
                    <conditionalNegotiation>Supported</conditionalNegotiation>
                    <renewal>Supported</renewal>
                    <humanCommunication>Supported</humanCommunication>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                </loan>
            </lendingCapabilities>
            <transferCapabilities>
                <incomingTransfer>
                    <serviceTypeSupported>Loan</serviceTypeSupported>
                    <originatingActionSupported>Received</originatingActionSupported>
                    <originatingActionSupported>ShippedReturn</originatingActionSupported>
                    <originatingActionSupported>Notification</originatingActionSupported>
                    <requirement>
                        <namespace>https://example.org/extensions/network-locate</namespace>
                        <rootElement>candidateSupplierSymbols</rootElement>
                        <extensionVersion>1</extensionVersion>
                        <requirementPurpose>Automation</requirementPurpose>
                    </requirement>
                    <automationRequirements>
                        <missingInputHandling>ManualReview</missingInputHandling>
                    </automationRequirements>
                </incomingTransfer>
            </transferCapabilities>
            <bibliographicCapabilities>
                <workflowRef>LendingLoan</workflowRef>
                <workflowRef>TransferRequest</workflowRef>
                <bibliographicRecordIdentifierCode>OCLC</bibliographicRecordIdentifierCode>
                <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
                <bibliographicItemIdentifierCode>ISSN</bibliographicItemIdentifierCode>
                <bibliographicItemIdentifierCode>DOI</bibliographicItemIdentifierCode>
                <localBibliographicIdentifiers>Supported</localBibliographicIdentifiers>
                <bibliographicMetadataMatching>Supported</bibliographicMetadataMatching>
                <bibliographicMatchInfo>
                    <matchingAlgorithm>https://example.org/match/title-author-date/v1</matchingAlgorithm>
                </bibliographicMatchInfo>
                <linkedDataIdentifierSupported ill:scheme="https://example.org/linked-data-types">BIBFRAME-Instance</linkedDataIdentifierSupported>
            </bibliographicCapabilities>
            <deliveryCapabilities>
                <deliveryChannel>
                    <channelId>network-print</channelId>
                    <workflowRef>LendingLoan</workflowRef>
                    <deliveryMethodSupported>Courier</deliveryMethodSupported>
                    <publicationTypeSupported>Book</publicationTypeSupported>
                    <itemFormatSupported>Printed</itemFormatSupported>
                </deliveryChannel>
            </deliveryCapabilities>
            <shippingCapabilities>
                <workflowRef>LendingLoan</workflowRef>
                <deliveryChannelRef>network-print</deliveryChannelRef>
                <trackingNumber>Supported</trackingNumber>
                <multiplePackages>Supported</multiplePackages>
                <alternateDeliveryAddress>Supported</alternateDeliveryAddress>
                <returnMethodSupported>Courier</returnMethodSupported>
                <returnMethodSupported>Mail</returnMethodSupported>
            </shippingCapabilities>
            <financialCapabilities>
                <workflowRef>LendingLoan</workflowRef>
                <currencySupported>USD</currencySupported>
                <billingMethodSupported>Invoice</billingMethodSupported>
                <paymentMethodSupported>IFM</paymentMethodSupported>
            </financialCapabilities>
            <patronCapabilities>
                <workflowRef>LendingLoan</workflowRef>
                <deliveryChannelRef>network-print</deliveryChannelRef>
                <supportedPatronModel>Institutional</supportedPatronModel>
            </patronCapabilities>
            <brokerCapabilities>
                <workflowRef>LendingLoan</workflowRef>
                <supplierReviewInfo>Supported</supplierReviewInfo>
                <reportedStatusInfo>Supported</reportedStatusInfo>
                <scopedStatusRequest>Supported</scopedStatusRequest>
                <scopedNotification>Supported</scopedNotification>
                <supplierReviewInterval>Supported</supplierReviewInterval>
                <lateResponseHandlingSupported>Reject</lateResponseHandlingSupported>
                <lateResponseHandlingSupported>Notify</lateResponseHandlingSupported>
                <scopeTypeSupported>Institution</scopeTypeSupported>
                <scopeTypeSupported>Network</scopeTypeSupported>
            </brokerCapabilities>
            <extensionsSupported>
                <namespace>https://example.org/extensions/network-locate</namespace>
                <rootElement>candidateSupplierSymbols</rootElement>
                <extensionVersion>1</extensionVersion>
                <messageContext>TransferRequest</messageContext>
                <workflowRef>TransferRequest</workflowRef>
            </extensionsSupported>
        </implementerProfile>
    </implementerProfileResponse>
</ISO18626Message>
```

## 4. Unavailable applicable profile

The requesting agency addresses The New School in PALCI in a separate illustrative exchange where the profile cannot be disclosed. The broker does not substitute its own network profile. This is a discovery outcome, neither an ILL state nor an authentication failure. For contrast with example 1, this example assumes different access/disclosure circumstances.

### Profile request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileRequest>
        <header>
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
            <timestamp>2027-01-01T15:00:08Z</timestamp>
            <messageId>profile-example-4-request</messageId>
        </header>
    </implementerProfileRequest>
</ISO18626Message>
```

### Profile response

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileResponse>
        <header>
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
            <timestamp>2027-01-01T15:00:09Z</timestamp>
            <messageId>profile-example-4-response</messageId>
            <inReplyTo>profile-example-4-request</inReplyTo>
        </header>
        <profileUnavailable>
            <note>An applicable institutional profile cannot be provided in this exchange.</note>
        </profileUnavailable>
    </implementerProfileResponse>
</ISO18626Message>
```

## 5. The New School within Rapido

NYU, in the illustrative PALCI source context, requests the member profile of The New School within a Rapido community. The member is identified by ISIL US-nnns, consistent with the use of ISIL identifiers for Rapido borrowing partners. The example uses that same identification for the profile subject. When The New School is the borrowing partner in a transaction, its requestingAgencyId carries ISIL US-nnns and its requestingNetworkId identifies the applicable Rapido community. The Alma institution code 01NYU_TNS is used only in the illustrative tenant-specific endpoint URL; it is not the protocol agency identifier. Rapido is the illustrative network identifier. A real Rapido pod or community with distinct capabilities would have its own assigned network identifier; a product name need not be a globally unique community identifier. The destination URL follows the tenant-specific endpoint pattern, with a fictional hostname. Neither the example network scheme nor the 2027 profile service is asserted to be deployed. This example advertises borrowing/lending of copies and print loans, with conditional negotiation and ordinary physical-loan workflows; it does not advertise ebook loans, transfer or Undo.

### Profile request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileRequest>
        <header>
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
                <agencyIdType ill:scheme="https://example.org/rapido/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>Rapido</agencyIdValue>
            </supplyingNetworkId>
            <timestamp>2027-01-01T15:00:10Z</timestamp>
            <messageId>profile-example-5-request</messageId>
        </header>
    </implementerProfileRequest>
</ISO18626Message>
```

### Profile response

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileResponse>
        <header>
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
                <agencyIdType ill:scheme="https://example.org/rapido/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>Rapido</agencyIdValue>
            </supplyingNetworkId>
            <timestamp>2027-01-01T15:00:11Z</timestamp>
            <messageId>profile-example-5-response</messageId>
            <inReplyTo>profile-example-5-request</inReplyTo>
        </header>
        <implementerProfile>
            <profileInfo>
                <profileId>TNS-rapido-member</profileId>
                <profileVersion>1</profileVersion>
                <lastUpdated>2027-01-01</lastUpdated>
            </profileInfo>
            <agencyInfo>
                <agencyId>
                    <agencyIdType>ISIL</agencyIdType>
                    <agencyIdValue>US-nnns</agencyIdValue>
                </agencyId>
                <networkId>
                    <agencyIdType ill:scheme="https://example.org/rapido/identifier-types">NetworkSymbol</agencyIdType>
                    <agencyIdValue>Rapido</agencyIdValue>
                </networkId>
                <alternateAgencyId>
                    <agencyIdType ill:scheme="https://example.org/oclc/identifier-types">OCLC</agencyIdType>
                    <agencyIdValue>ZMU</agencyIdValue>
                </alternateAgencyId>
                <name>The New School Libraries</name>
                <physicalAddress>
                    <line1>63 Fifth Avenue</line1>
                    <locality>New York</locality>
                    <postalCode>10003</postalCode>
                    <region>NY</region>
                    <country>US</country>
                    <name>The New School Libraries</name>
                </physicalAddress>
            </agencyInfo>
            <implementationInfo>
                <softwareName>Alma / Rapido</softwareName>
                <vendor>Ex Libris</vendor>
                <protocolVersion>2021</protocolVersion>
                <protocolVersion>2027</protocolVersion>
                <endpoint>https://rapido.example.org/view/iso18626/01NYU_TNS?type=iso18626</endpoint>
            </implementationInfo>
            <authenticationInfo>
                <sendingModel>OAuth2</sendingModel>
                <sendingModel>PKI</sendingModel>
                <receivingModel>OAuth2</receivingModel>
                <oauthInfo>
                    <grantType>client_credentials</grantType>
                    <clientAuthenticationMethod>private_key_jwt</clientAuthenticationMethod>
                    <tokenType>Bearer</tokenType>
                    <issuerMetadataURL>https://rapido.example.org/auth/.well-known/oauth-authorization-server</issuerMetadataURL>
                    <resourceMetadataURL>https://rapido.example.org/.well-known/oauth-protected-resource</resourceMetadataURL>
                    <audience>https://rapido.example.org/view/iso18626/01NYU_TNS?type=iso18626</audience>
                    <expectedTokenLifetime>PT5M</expectedTokenLifetime>
                </oauthInfo>
                <pkiInfo>
                    <trustArrangement>Distributed</trustArrangement>
                    <credentialFormat>X509</credentialFormat>
                    <signatureAlgorithm>rsa-pss-sha512</signatureAlgorithm>
                </pkiInfo>
            </authenticationInfo>
            <borrowingCapabilities>
                <copy>
                    <cancellation>Supported</cancellation>
                    <conditionalNegotiation>Supported</conditionalNegotiation>
                    <humanCommunication>Supported</humanCommunication>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                    <copyrightComplianceSupported>US-CCG</copyrightComplianceSupported>
                    <copyrightComplianceSupported>US-CCL</copyrightComplianceSupported>
                </copy>
                <loan>
                    <cancellation>Supported</cancellation>
                    <conditionalNegotiation>Supported</conditionalNegotiation>
                    <humanCommunication>Supported</humanCommunication>
                    <willSupply>SupportedNotNormallyUsed</willSupply>
                    <renewal ill:deliveryChannelRef="print-loan">Supported</renewal>
                    <recall ill:deliveryChannelRef="print-loan">Supported</recall>
                    <multiVolume ill:deliveryChannelRef="print-loan">Supported</multiVolume>
                    <received ill:deliveryChannelRef="print-loan">Supported</received>
                    <shippedReturn ill:deliveryChannelRef="print-loan">Supported</shippedReturn>
                    <lost ill:deliveryChannelRef="print-loan">Supported</lost>
                    <found ill:deliveryChannelRef="print-loan">Supported</found>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                </loan>
            </borrowingCapabilities>
            <lendingCapabilities>
                <copy>
                    <cancellation>Supported</cancellation>
                    <conditionalNegotiation>Supported</conditionalNegotiation>
                    <humanCommunication>Supported</humanCommunication>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                    <copyrightComplianceSupported>US-CCG</copyrightComplianceSupported>
                    <copyrightComplianceSupported>US-CCL</copyrightComplianceSupported>
                </copy>
                <loan>
                    <cancellation>Supported</cancellation>
                    <willSupply>Supported</willSupply>
                    <renewal>Supported</renewal>
                    <recall>Supported</recall>
                    <shippedForward>Supported</shippedForward>
                    <received>Supported</received>
                    <shippedReturn>Supported</shippedReturn>
                    <conditionalNegotiation>Supported</conditionalNegotiation>
                    <multiVolume>Supported</multiVolume>
                    <lost>Supported</lost>
                    <declaredLost>Supported</declaredLost>
                    <damaged>Supported</damaged>
                    <found>Supported</found>
                    <claimReturned>Supported</claimReturned>
                    <humanCommunication>Supported</humanCommunication>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                </loan>
            </lendingCapabilities>
            <bibliographicCapabilities>
                <workflowRef>BorrowingCopy</workflowRef>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingCopy</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <bibliographicRecordIdentifierCode>OCLC</bibliographicRecordIdentifierCode>
                <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
                <bibliographicItemIdentifierCode>ISSN</bibliographicItemIdentifierCode>
                <bibliographicItemIdentifierCode>DOI</bibliographicItemIdentifierCode>
                <localBibliographicIdentifiers>Supported</localBibliographicIdentifiers>
                <bibliographicMetadataMatching>Supported</bibliographicMetadataMatching>
                <bibliographicMatchInfo>
                    <matchingAlgorithm>https://example.org/match/title-author-date/v1</matchingAlgorithm>
                </bibliographicMatchInfo>
                <linkedDataIdentifierSupported ill:scheme="https://example.org/linked-data-types">BIBFRAME-Instance</linkedDataIdentifierSupported>
            </bibliographicCapabilities>
            <deliveryCapabilities>
                <deliveryChannel>
                    <channelId>pdf-copy</channelId>
                    <workflowRef>BorrowingCopy</workflowRef>
                    <workflowRef>LendingCopy</workflowRef>
                    <deliveryMethodSupported>URL</deliveryMethodSupported>
                    <publicationTypeSupported>Article</publicationTypeSupported>
                    <publicationTypeSupported>Chapter</publicationTypeSupported>
                    <itemFormatSupported>PDF</itemFormatSupported>
                    <downloadMethodSupported ill:scheme="https://example.org/download-methods/1">HTTPS</downloadMethodSupported>
                    <mimeTypeSupported>application/pdf</mimeTypeSupported>
                </deliveryChannel>
                <deliveryChannel>
                    <channelId>print-loan</channelId>
                    <workflowRef>BorrowingLoan</workflowRef>
                    <workflowRef>LendingLoan</workflowRef>
                    <deliveryMethodSupported>Courier</deliveryMethodSupported>
                    <publicationTypeSupported>Book</publicationTypeSupported>
                    <itemFormatSupported>Printed</itemFormatSupported>
                </deliveryChannel>
            </deliveryCapabilities>
            <shippingCapabilities>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <deliveryChannelRef>print-loan</deliveryChannelRef>
                <trackingNumber>Supported</trackingNumber>
                <multiplePackages>Supported</multiplePackages>
                <alternateDeliveryAddress>Supported</alternateDeliveryAddress>
                <returnMethodSupported>Courier</returnMethodSupported>
                <returnMethodSupported>Mail</returnMethodSupported>
            </shippingCapabilities>
            <financialCapabilities>
                <workflowRef>BorrowingCopy</workflowRef>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingCopy</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <currencySupported>USD</currencySupported>
                <billingMethodSupported>Invoice</billingMethodSupported>
                <paymentMethodSupported>BankTransfer</paymentMethodSupported>
            </financialCapabilities>
            <patronCapabilities>
                <workflowRef>BorrowingCopy</workflowRef>
                <workflowRef>LendingCopy</workflowRef>
                <deliveryChannelRef>pdf-copy</deliveryChannelRef>
                <supportedPatronModel>Institutional</supportedPatronModel>
            </patronCapabilities>
            <patronCapabilities>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <deliveryChannelRef>print-loan</deliveryChannelRef>
                <supportedPatronModel>Institutional</supportedPatronModel>
            </patronCapabilities>
        </implementerProfile>
    </implementerProfileResponse>
</ISO18626Message>
```

## 6. The New School within OCLC WorldShare ILL

NYU, in the illustrative PALCI source context, requests the member profile of The New School within OCLC WorldShare ILL. The destination member identifier is ZMU, qualified by the illustrative OCLC identifier scheme. WorldShareILL identifies the example network scope, not an OCLC-assigned registered network identifier. The shared network endpoint is a fictional URL, with no institution code embedded in the path. The endpoint selects the applicable member by the authorized agency/network pair. This example advertises copies via ArticleExchange, print loans and IFM settlement; it omits conditional negotiation, multivolume, ebook, transfer and Undo support for contrast. The declared capabilities are invented for the example and are not a statement about current OCLC or New School features.

### Profile request

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileRequest>
        <header>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/oclc/identifier-types">OCLC</agencyIdType>
                <agencyIdValue>ZMU</agencyIdValue>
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
                <agencyIdType ill:scheme="https://example.org/oclc/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>WorldShareILL</agencyIdValue>
            </supplyingNetworkId>
            <timestamp>2027-01-01T15:00:12Z</timestamp>
            <messageId>profile-example-6-request</messageId>
        </header>
    </implementerProfileRequest>
</ISO18626Message>
```

### Profile response

```xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 ill:version="2027">
    <implementerProfileResponse>
        <header>
            <supplyingAgencyId>
                <agencyIdType ill:scheme="https://example.org/oclc/identifier-types">OCLC</agencyIdType>
                <agencyIdValue>ZMU</agencyIdValue>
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
                <agencyIdType ill:scheme="https://example.org/oclc/identifier-types">NetworkSymbol</agencyIdType>
                <agencyIdValue>WorldShareILL</agencyIdValue>
            </supplyingNetworkId>
            <timestamp>2027-01-01T15:00:13Z</timestamp>
            <messageId>profile-example-6-response</messageId>
            <inReplyTo>profile-example-6-request</inReplyTo>
        </header>
        <implementerProfile>
            <profileInfo>
                <profileId>TNS-oclc-member</profileId>
                <profileVersion>1</profileVersion>
                <lastUpdated>2027-01-01</lastUpdated>
            </profileInfo>
            <agencyInfo>
                <agencyId>
                    <agencyIdType ill:scheme="https://example.org/oclc/identifier-types">OCLC</agencyIdType>
                    <agencyIdValue>ZMU</agencyIdValue>
                </agencyId>
                <networkId>
                    <agencyIdType ill:scheme="https://example.org/oclc/identifier-types">NetworkSymbol</agencyIdType>
                    <agencyIdValue>WorldShareILL</agencyIdValue>
                </networkId>
                <alternateAgencyId>
                    <agencyIdType>ISIL</agencyIdType>
                    <agencyIdValue>US-nnns</agencyIdValue>
                </alternateAgencyId>
                <name>The New School Libraries</name>
                <physicalAddress>
                    <line1>63 Fifth Avenue</line1>
                    <locality>New York</locality>
                    <postalCode>10003</postalCode>
                    <region>NY</region>
                    <country>US</country>
                    <name>The New School Libraries</name>
                </physicalAddress>
            </agencyInfo>
            <implementationInfo>
                <softwareName>WorldShare ILL</softwareName>
                <vendor>OCLC</vendor>
                <protocolVersion>2021</protocolVersion>
                <protocolVersion>2027</protocolVersion>
                <endpoint>https://worldshare.example.org/iso18626</endpoint>
            </implementationInfo>
            <authenticationInfo>
                <sendingModel>OAuth2</sendingModel>
                <sendingModel>PKI</sendingModel>
                <receivingModel>OAuth2</receivingModel>
                <oauthInfo>
                    <grantType>client_credentials</grantType>
                    <clientAuthenticationMethod>private_key_jwt</clientAuthenticationMethod>
                    <tokenType>Bearer</tokenType>
                    <issuerMetadataURL>https://oclc.example.org/auth/.well-known/oauth-authorization-server</issuerMetadataURL>
                    <resourceMetadataURL>https://oclc.example.org/.well-known/oauth-protected-resource</resourceMetadataURL>
                    <audience>https://worldshare.example.org/iso18626</audience>
                    <expectedTokenLifetime>PT5M</expectedTokenLifetime>
                </oauthInfo>
                <pkiInfo>
                    <trustArrangement>Distributed</trustArrangement>
                    <credentialFormat>X509</credentialFormat>
                    <signatureAlgorithm>rsa-pss-sha512</signatureAlgorithm>
                </pkiInfo>
            </authenticationInfo>
            <borrowingCapabilities>
                <copy>
                    <cancellation>Supported</cancellation>
                    <humanCommunication>Supported</humanCommunication>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                    <copyrightComplianceSupported>US-CCG</copyrightComplianceSupported>
                    <copyrightComplianceSupported>US-CCL</copyrightComplianceSupported>
                </copy>
                <loan>
                    <cancellation>Supported</cancellation>
                    <humanCommunication>Supported</humanCommunication>
                    <willSupply>SupportedNotNormallyUsed</willSupply>
                    <renewal ill:deliveryChannelRef="print-loan">Supported</renewal>
                    <recall ill:deliveryChannelRef="print-loan">Supported</recall>
                    <received ill:deliveryChannelRef="print-loan">Supported</received>
                    <shippedReturn ill:deliveryChannelRef="print-loan">Supported</shippedReturn>
                    <lost ill:deliveryChannelRef="print-loan">Supported</lost>
                    <found ill:deliveryChannelRef="print-loan">Supported</found>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                </loan>
            </borrowingCapabilities>
            <lendingCapabilities>
                <copy>
                    <cancellation>Supported</cancellation>
                    <humanCommunication>Supported</humanCommunication>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                    <copyrightComplianceSupported>US-CCG</copyrightComplianceSupported>
                    <copyrightComplianceSupported>US-CCL</copyrightComplianceSupported>
                </copy>
                <loan>
                    <cancellation>Supported</cancellation>
                    <willSupply>Supported</willSupply>
                    <renewal>Supported</renewal>
                    <recall>Supported</recall>
                    <shippedForward>Supported</shippedForward>
                    <received>Supported</received>
                    <shippedReturn>Supported</shippedReturn>
                    <lost>Supported</lost>
                    <declaredLost>Supported</declaredLost>
                    <damaged>Supported</damaged>
                    <found>Supported</found>
                    <claimReturned>Supported</claimReturned>
                    <humanCommunication>Supported</humanCommunication>
                    <serviceLevelSupported>Normal</serviceLevelSupported>
                </loan>
            </lendingCapabilities>
            <bibliographicCapabilities>
                <workflowRef>BorrowingCopy</workflowRef>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingCopy</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <bibliographicRecordIdentifierCode>OCLC</bibliographicRecordIdentifierCode>
                <bibliographicItemIdentifierCode>ISBN</bibliographicItemIdentifierCode>
                <bibliographicItemIdentifierCode>ISSN</bibliographicItemIdentifierCode>
                <bibliographicItemIdentifierCode>DOI</bibliographicItemIdentifierCode>
                <localBibliographicIdentifiers>Supported</localBibliographicIdentifiers>
                <bibliographicMetadataMatching>Supported</bibliographicMetadataMatching>
                <bibliographicMatchInfo>
                    <matchingAlgorithm>https://example.org/match/title-author-date/v1</matchingAlgorithm>
                </bibliographicMatchInfo>
                <linkedDataIdentifierSupported ill:scheme="https://example.org/linked-data-types">BIBFRAME-Instance</linkedDataIdentifierSupported>
            </bibliographicCapabilities>
            <deliveryCapabilities>
                <deliveryChannel>
                    <channelId>pdf-copy</channelId>
                    <workflowRef>BorrowingCopy</workflowRef>
                    <workflowRef>LendingCopy</workflowRef>
                    <deliveryMethodSupported>ArticleExchange</deliveryMethodSupported>
                    <publicationTypeSupported>Article</publicationTypeSupported>
                    <publicationTypeSupported>Chapter</publicationTypeSupported>
                    <itemFormatSupported>PDF</itemFormatSupported>
                    <downloadMethodSupported ill:scheme="https://example.org/download-methods/1">HTTPS</downloadMethodSupported>
                    <mimeTypeSupported>application/pdf</mimeTypeSupported>
                </deliveryChannel>
                <deliveryChannel>
                    <channelId>print-loan</channelId>
                    <workflowRef>BorrowingLoan</workflowRef>
                    <workflowRef>LendingLoan</workflowRef>
                    <deliveryMethodSupported>Courier</deliveryMethodSupported>
                    <publicationTypeSupported>Book</publicationTypeSupported>
                    <itemFormatSupported>Printed</itemFormatSupported>
                </deliveryChannel>
            </deliveryCapabilities>
            <shippingCapabilities>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <deliveryChannelRef>print-loan</deliveryChannelRef>
                <trackingNumber>Supported</trackingNumber>
                <returnMethodSupported>Courier</returnMethodSupported>
                <returnMethodSupported>Mail</returnMethodSupported>
            </shippingCapabilities>
            <financialCapabilities>
                <workflowRef>BorrowingCopy</workflowRef>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingCopy</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <currencySupported>USD</currencySupported>
                <billingMethodSupported>Invoice</billingMethodSupported>
                <paymentMethodSupported>IFM</paymentMethodSupported>
            </financialCapabilities>
            <patronCapabilities>
                <workflowRef>BorrowingCopy</workflowRef>
                <workflowRef>LendingCopy</workflowRef>
                <deliveryChannelRef>pdf-copy</deliveryChannelRef>
                <supportedPatronModel>Institutional</supportedPatronModel>
            </patronCapabilities>
            <patronCapabilities>
                <workflowRef>BorrowingLoan</workflowRef>
                <workflowRef>LendingLoan</workflowRef>
                <deliveryChannelRef>print-loan</deliveryChannelRef>
                <supportedPatronModel>Institutional</supportedPatronModel>
            </patronCapabilities>
        </implementerProfile>
    </implementerProfileResponse>
</ISO18626Message>
```

## 7. Interpretation and review checks

| Example | What the recipient can determine |
|---|---|
| Institution in PALCI | Supports PDF copy exchange, print borrowing/lending and ebook borrowing only. Print renewal does not imply electronic renewal. Linked retry is distinct from conversion in place. |
| Direct | Supports direct lending copies only. No assumption of network profile inheritance. |
| Network | The addressed broker advertises loan service and transparent review/reporting. Actual supplying agency information remains required at fulfillment. |
| Unavailable | Capability support is unknown, not an empty or negative declaration. |
| Institution in Rapido | Tenant-shaped endpoint and community-specific member identity; example supports copy and print workflows with conditional negotiation. |
| Institution in WorldShare ILL | Shared endpoint, OCLC-qualified ZMU and a separate network scope; example supports ArticleExchange and IFM. |

### Comparison of institutional membership and profile routing

Each institutional example identifies The New School Libraries (ISIL US-nnns), but the applicable profiles are not interchangeable.

| Context | Addressed agency type / value | Supplying network | Example endpoint routing |
|---|---|---|---|
| Direct | ISIL / US-nnns | Omitted | Institution endpoint |
| PALCI | ISIL / US-nnns (member alias TNS) | PALCI | Institution endpoint in network context |
| Rapido | ISIL / US-nnns | Rapido | Tenant-specific endpoint (Alma code 01NYU_TNS in URL) |
| OCLC WorldShare ILL | OCLC / ZMU | WorldShareILL | Shared network endpoint; member selected from the header |

The Rapido and OCLC network values and the OCLC agency identifier type are qualified by their respective illustrative scheme URIs. ISIL is the agency identifier for the Rapido example and an alternate institutional identifier for OCLC. The ISIL and network identifier together identify the applicable Rapido member profile. An endpoint tenant code is not an agency identifier merely because it appears in the URL. An alternate identifier does not declare membership in, access to, or capability support within another network. The source PALCI context in the last two examples illustrates cross-network discovery; no access is implied merely by sending these identifiers. Authentication and independently established authorization still precede processing.

Different receiving endpoints MAY return distinct effective profiles for the same institution, and one shared endpoint MAY return distinct profiles for many institutions. Where multiple Rapido communities have different effective capabilities, each needs separately identifiable scope; do not assume that all installations of one product define a single community.

The examples are checked for XML well-formedness, envelope namespace, message identity/correlation, scope and workflow/channel reference integrity. XSD compilation and validation, complete registry reconciliation, and protocol conformance tests follow committee review.
