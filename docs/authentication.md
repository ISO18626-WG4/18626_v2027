# Authentication and authorization

**ISO 18626:2027 — Draft for committee review**  
**Date:** 2026-12-30

## 1 Scope

This section specifies authentication and authorization of ISO 18626 exchanges, including direct agency communication, hosted applications, hub-and-spoke brokerage, and authorized communication between independently administered resource-sharing networks. It applies to all six core messages and to operations communicated through permitted extensions.

Authentication and authorization SHALL be performed at the transport or security acceptance boundary before a message is admitted to ISO 18626 business processing. Security verification MAY be performed by the receiving application or by an authorized gateway acting for it. The receiving application SHALL enforce the resulting authorization decision.

This section does not prescribe supplier selection, lending policy, local staff authentication, patron authentication, directory governance, or the management of institutional identity infrastructure. Authentication of a technical entity SHALL NOT, of itself, establish authorization to act for an agency.

### 1.1 Supported security models

| Model | Description | Conformance |
|---|---|---|
| A — OAuth 2.0 | Machine-to-machine access tokens issued by an authorization service recognized by the receiving endpoint. | Mandatory to implement for sending systems; an available receiving mechanism. |
| B — PKI digital signatures | Asymmetric HTTP message signatures verified using independently trusted public-key credentials. | Mandatory to implement for sending systems; an available receiving mechanism. |
| C — OpenID Federation | Federated public-key trust establishment combined with OAuth authorization; MAY also use Model B message signatures. | Optional. |

A sending implementation SHALL support Models A and B. A receiving implementation SHALL support at least one of Models A and B and MAY support both. Model C SHALL be optional. Support for Model C SHALL NOT replace the mandatory-to-implement sending requirements or the minimum receiving requirement.

An implementation MAY combine the models. A receiving endpoint MAY require a particular supported model or a compatible combination under its published security policy. A sender SHALL NOT silently downgrade an exchange following authentication failure, discovery failure or incompatible security requirements.

NOTE — The obligation to implement both sending mechanisms does not require a library to deploy two authorization infrastructures or use both mechanisms on every exchange. The receiver's accepted mechanisms govern each exchange. A deployment requiring additional optional mechanisms will also require compatible sender capabilities.

This standard SHALL NOT require a single centralized directory, certificate authority, authorization server, federation operator or common institutional identifier registry. It SHALL NOT require that all participants use the same software or that every agency represented by a broker hold a separate technical signing credential.

## 2 Identification, authentication and authorization

### 2.1 Distinct identities and responsibilities

| Concept | Meaning |
|---|---|
| Technical principal | The authenticated application, service, agency endpoint, gateway or broker performing the exchange. |
| Protocol party | The requesting or supplying agency identified for the particular ISO 18626 exchange. |
| Originating requesting institution | The institution represented by requestingAgencyInfo, including when a network acts as a protocol party. |
| Actual supplying institution | The institution that fulfills the request, identified in accordance with the supplierInfo provisions. |
| Network participation | The independently established association of an institution or application with a network or tenant. |
| Authorization | Permission for the technical principal to perform a specified operation in the applicable agency, network and transaction context. |
| Trust anchor | A credential or authority independently established as trusted for defined purposes. |

The technical principal, protocol parties, actual institutions and network participants SHALL be distinguishable even where they are operated by the same organization.

For an incoming message, the receiving system SHALL establish:

- the identity and authenticity of the technical sender;
- the binding of that sender to its credential;
- the authority of the sender to act for the sending protocol party and, where applicable, for any institution it purports to represent;
- the permitted message type, direction, operation and destination;
- the sender's authority over the identified transaction, where a transaction already exists; and
- any applicable network, tenant, delegation, validity and credential-status restrictions.

A receiving system MAY inspect authenticated message content and consult existing transaction records to determine authorization. This inspection SHALL NOT create a request, initiate supplier selection, alter a transaction or perform another business operation before authorization succeeds.

For a validly authenticated and authorized actor, an operation that is not permissible in the current business lifecycle SHALL be handled according to the applicable ISO 18626 business or error-handling rules. A lack of authority to act on the transaction SHALL be distinguished from an authorized actor's attempt to perform an invalid lifecycle transition.

### 2.2 Agency identifiers and symbol mappings

The existing namespace-qualified agency identifier model SHALL be used. The identifier scheme, applicable assigning authority, symbol value and relevant network or tenant context SHALL be considered when interpreting institutional identity. Equality of unqualified symbol strings SHALL NOT establish that two agencies are identical.

An institution MAY have multiple identifiers or participate in multiple networks using the same identifier. Independently verified mappings MAY associate these identifiers with the same institution. No single mandatory canonical identifier scheme is introduced. An ISIL MAY serve as a common institutional identifier where it is available and appropriate.

| Institution (illustrative) | Identifier scheme | Value | Participation |
|---|---|---|---|
| The New School Libraries | ISIL | US-nnns | Rapido |
| The New School Libraries | ISIL | US-nnns | PALCI/EZBorrow |
| The New School Libraries | OCLC-assigned symbol | ZMU | WorldShare |

The mapping of a symbol to an institution, verification of network membership, authentication of a technical principal and grant of authority to represent an institution SHALL be treated as separate facts. A receiver MAY use a verified local symbol for internal processing, but SHALL preserve the identity and roles established for the protocol exchange.

Neither an alternateAgencyId, an agencyIdUri, a requestingNetworkId or supplyingNetworkId, a requestReference, an endpoint address, nor an implementer-profile entry SHALL constitute proof of identity or authority solely by its inclusion in a message or record. A URI used for discovery SHALL NOT establish trust merely because it was supplied by the sender.

Mappings SHOULD record the assigning authority, scheme, value, participation context, verification provenance, effective period and current status. Corrections or revocations of a mapping SHALL NOT automatically revoke unrelated network participation or institutional credentials.

## 3 Common transport and security requirements

### 3.1 Secure communication

All exchanges under this section SHALL use HTTPS with TLS configured according to applicable current security requirements. The sender SHALL validate the receiving endpoint's identity. Certificate validation SHALL NOT be disabled as a consequence of using an application-level credential.

A gateway MAY perform TLS termination, token validation, signature verification or authorization checks on behalf of the receiving application. Where this occurs, identity and authorization information SHALL be conveyed to the application over a protected, authenticated path. The application SHALL reject attempts to bypass the gateway or to supply unverified identity assertions through client-controlled headers.

The authorization service, trust directory or federation service MAY be operated independently of the ISO 18626 endpoint. The transport/security acceptance boundary SHALL remain effective irrespective of where these services are deployed.

### 3.2 Message and confirmation correlation

The messageId assigned under the common message correlation requirements SHALL identify a logical message independently of its transaction identifier. A retransmission of the same logical message SHALL retain its messageId and substantive content. A new business event SHALL receive a new messageId.

The receiver SHALL detect replay and prevent repeated application of the same logical operation. Duplicate detection SHALL be scoped to the verified assigning agency's message identifier space and the applicable exchange context, rather than to a transient bearer token, TLS connection or individual signing key. Credential rotation or renewal SHALL NOT defeat duplicate detection. Where the same identifier is reused with conflicting substantive content, the receiver SHALL NOT apply that content as a second operation.

Authentication material MAY change between retransmissions. For example, a client MAY acquire a fresh access token or create a fresh HTTP signature for a retransmitted message. This SHALL NOT change the business meaning or extend an existing proposal, review or need-before deadline.

A confirmation SHALL be correlated to the specific original message by inReplyTo in accordance with the common confirmation contract. Authentication success, token issuance, a valid signature or an HTTP success status SHALL NOT, of itself, constitute business acceptance, confirmation of fulfillment or acceptance of a conditional proposal.

Synchronous HTTP responses SHALL originate from the authenticated receiving endpoint or authorized gateway and be protected by the applicable security model. An independently transmitted confirmation or agency message SHALL undergo the same security checks as any other independently transmitted ISO message.

### 3.3 Legacy XML authentication fields

The existing requestingAgencyAuthentication element, including accountId and securityCode, is retained structurally in this draft. It SHALL NOT replace or circumvent the transport-level security requirements of this section. Its presence SHALL NOT establish sender identity or authority without independent verification.

OAuth access tokens, client secrets, private keys and HTTP message-signature material SHALL NOT be conveyed in ISO 18626 transaction XML, humanCommunication, note or extension content as a substitute for the specified security mechanisms. Security credentials SHALL NOT be passed in URI query parameters.

NOTE — Retention of the legacy fields avoids an incidental schema removal in this amendment. Their future deprecation, continued use for legacy integration, and any explicit cross-version compatibility arrangements remain matters for committee review. An older endpoint's support for those fields alone SHALL NOT constitute conformance to this section.

## 4 Model A — OAuth 2.0

### 4.1 OAuth profile

An OAuth implementation SHALL support the Client Credentials grant defined in RFC 6749 for machine-to-machine exchanges. The sending client SHALL authenticate to an authorization server recognized by the destination resource server. The resource server SHALL enforce authorization for the requested resource and operation.

Access tokens SHALL be transmitted using the applicable OAuth HTTP authorization mechanism over HTTPS. A bearer token SHALL use the Authorization header in accordance with RFC 6750. A sender-constrained token SHALL be used according to its applicable proof-of-possession profile. Authorization credentials SHALL NOT be embedded in the ISO message.

The sender SHALL obtain a token appropriate to the destination. The receiver SHALL validate the token through trusted issuer configuration, including the applicable issuer, audience, expiry, token status, client identity and permitted operations. For a self-contained token, the receiver SHALL validate its integrity and claims; for an opaque token, the receiver SHALL establish token validity and authorization through an authenticated validation arrangement with the issuer (for example, RFC 7662 introspection). A token that is valid for another resource SHALL NOT be accepted.

Authority to represent an agency SHALL be established through verified token claims or equivalent trusted authorization information bound to the client and token. A client identity, issuer identity or application permission alone SHALL NOT confer authority over every agency or transaction.

The OAuth implementation SHOULD follow RFC 9700, including audience restriction, asymmetric client authentication where feasible and sender-constrained access tokens to mitigate token theft. An implementation MAY use certificate-bound access tokens (RFC 8705) or DPoP (RFC 9449) when supported by the applicable profile. The precise mandatory interoperable client-authentication method, token profile and sender-constraining method remain committee decisions identified in Annex B.

OAuth is a framework for authorized access. Use of an OAuth access token and HTTPS SHALL NOT be represented as proof that an individual ISO XML message has been digitally signed by the originating institution.

### 4.2 Discovery and authorization services

An implementing agency MAY operate its own authorization server or use an institutional, commercial, cloud-hosted, vendor-managed, consortium-managed or federated authorization service. An authorization service SHALL NOT be required to be dedicated to resource sharing.

The receiving endpoint SHALL make its accepted OAuth security requirements discoverable through its implementer profile and associated trusted metadata. RFC 9728 protected resource metadata and RFC 8414 authorization server metadata SHOULD be used where applicable. Discovery SHALL NOT cause a sender or receiver to trust an unverified issuer, token endpoint, key set or resource endpoint.

The receiving system SHALL enforce its authorization policy whether tokens are issued by its own authorization service or by an independently operated trusted service.

### 4.3 Authorization scope

OAuth permissions SHALL be sufficient to distinguish the authorized operations of a technical client, and SHALL be evaluated together with agency representation, destination, network scope and transaction authority.

The following are illustrative permission categories; they are not assigned wire-level scope strings in this draft.

| Permission category | Application |
|---|---|
| Request initiation | Submit a Request for an authorized requesting agency. |
| Requester operations | Perform permitted RequestingAgencyMessage operations for an established exchange. |
| Supplier operations | Perform permitted SupplyingAgencyMessage operations for an established exchange. |
| Network submission | Submit a request to an authorized network under the applicable routing relationship. |
| Transfer initiation or management | Perform permitted TransferRequest operations under the defined hand-off. |
| Query and notification | Perform authorized status inquiries or send information to an authorized audience. |

Scope and associated agency permissions SHALL NOT substitute for the capabilities and operational policies disclosed through the implementer profile. A receiver SHALL NOT infer that a valid token guarantees that the requested service can be fulfilled.

### 4.4 Token lifetime and lifecycle

Tokens SHALL have bounded validity. The client SHALL obtain a new token when necessary without creating a new resource-sharing transaction. Token expiry, credential expiry or authorization-service unavailability SHALL NOT close, cancel, extend or otherwise modify a loan, condition set or financial obligation.

Each independent transmission to another protected endpoint SHALL use a token appropriate to that endpoint. A broker SHALL NOT forward a token to a different audience. A supplier or broker sending an independent reverse-direction message SHALL obtain its own authorized token.

### 4.5 Enterprise deployment (informative)

An institution MAY protect its ISO 18626 web service through an enterprise authorization platform such as Microsoft Entra ID. A partner's application uses the Client Credentials grant, obtains a token for the protected resource and submits an ISO 18626 message. The gateway or application validates the token and separately checks the partner's agency representation and transaction authority.

    Partner application --> Recognized enterprise authorization service
    Partner application <-- Audience-restricted access token
    Partner application --> Protected ISO 18626 web service (XML + token)
    Security boundary   --> Authorized ISO 18626 application

This is an illustrative Royal Danish Library-style enterprise architecture, based on committee discussion; no assertion is made about the library's actual credential configuration or OAuth implementation.

## 5 Model B — PKI digital signatures

### 5.1 Common requirements

PKI implementations SHALL use asymmetric credentials to authenticate independent HTTP transmissions and SHALL verify the integrity of the ISO message content. A mathematically valid signature SHALL NOT of itself establish institutional identity, network membership, delegated authority or transaction authorization.

The receiver SHALL establish trust in the signing key independently of the message's claim to identity. Acceptable credentials MAY include a verified raw public key (for example, RFC 7517 JWK), an independently verified self-signed X.509 certificate, or a certificate issued under an accepted PKI trust policy (RFC 5280). Self-signature alone SHALL NOT establish trust in a credential.

Enrollment and binding of a signing credential SHALL include verification of the identity controlling the credential and proof of possession of the corresponding private key, or equivalent evidence established by a trusted authority. Credential status and its binding to the technical principal SHALL remain verifiable.

### 5.2 Trust establishment models

The following arrangements MAY be used separately or in combination. They do not alter the ISO 18626 message structure or the HTTP signature mechanism.

| Trust model | Trust establishment | Deployment |
|---|---|---|
| Bilateral public-key exchange | Parties independently verify and exchange keys or certificate bindings and maintain approved partner records. | No common directory or centralized issuer is required. |
| Directory-based PKI | A trusted directory publishes or supplies verified technical identities, keys, mappings and applicable declarations of authority. | Suitable for institutional, vendor, consortium or national registries. |
| Distributed PKI | Independently operated authorities establish trust using validated certificate paths or signed assertions anchored in independently established trust. | No common operational directory is required. Multiple authorities or distributed publication arrangements MAY participate. |

The supported means of obtaining trusted credentials and authorization evidence SHALL be discoverable by participating partners. The trust model SHALL NOT require the receiver to accept keys, identity claims or authority statements merely because they are published by the sender.

#### 5.2.1 Bilateral public-key exchange

A pair of communicating entities MAY establish trust through an independently verified exchange of public keys or certificate fingerprints. Each entity SHALL establish the relationship between the credential and its controlling principal and record the authorized agency and operation scope.

Exchange of keys MAY be automated only where the identity binding and source of trust are independently verifiable. First contact with an unverified service SHALL NOT establish trust solely because that service presents a key or successfully signs a response.

#### 5.2.2 Directory-based PKI

A directory MAY maintain verified institutional identity, participation, technical credential and delegation records. It MAY provide public or restricted access, subject to its governance and access-control policy.

A directory that acts as an authority SHALL be trusted for the particular claims it supplies. A recipient SHALL validate the provenance, integrity, validity and current status of the record or applicable signed assertion. Directory publication alone SHALL NOT establish authority to act for an institution unless that directory or its identified issuer is trusted to establish that authority.

A directory SHALL NOT be required to perform live supplier selection, maintain the transaction state or make financial decisions.

#### 5.2.3 Distributed PKI

Independent institutions, vendors, networks, national organizations or other trusted authorities MAY publish credentials and verifiable assertions without using a common operational registry. A relying receiver SHALL validate the relevant chain of trust to an independently established trust anchor and check the issuer's authority for each material claim.

A distributed trust arrangement MAY use one or more certificate authorities, independently operated registries, cross-recognition of approved authorities, or portable signed assertions. A signed assertion MAY be supplied directly, obtained from trusted publication infrastructure or resolved through an authorized service.

No particular issuer topology, global root, single identifier registry or trust-discovery service is mandated. A valid certification path or issuer signature SHALL NOT imply unrestricted agency representation. Federation, membership, identity verification and operation-level authority SHALL be evaluated separately.

### 5.3 Delegation evidence

A broker or hosted application MAY use its own signing key to act for authorized agencies. The recipient SHALL establish the delegated authority through independently verified records or signed assertions, in accordance with Section 7.

A signed delegation assertion SHALL bind the authorized technical principal or credential to the represented agency or verifiable class of agencies and to the applicable permitted operations, audience or destination scope, effective period and limits on delegation. Its issuer's authority, integrity and current validity SHALL be checked independently of verification of the message signature.

Identity-mapping assertions, membership assertions and grants of authority SHALL be distinguishable. An issuer authorized only to attest membership SHALL NOT be treated as an issuer of operational authority unless an independently verified grant authorizes the relevant operations on the basis of that membership.

### 5.4 HTTP message signing

ISO 18626 XML SHALL remain in the HTTP message body. An implementation using Model B SHALL carry signatures in the RFC 9421 Signature and Signature-Input fields. It SHALL include an RFC 9530 Content-Digest field for the transmitted ISO content and SHALL cover that field in the signature.

The receiver SHALL recompute and validate the content digest, verify the signature using a currently approved key, and verify the covered HTTP components and signature validity parameters before authorizing business processing. The signature key identifier (keyid) SHALL be treated as a key reference rather than as independent evidence of trust.

The proposed common coverage sets for committee review are:

| Transmission | Required covered components (candidate baseline) |
|---|---|
| HTTP request carrying ISO XML | @method, @target-uri, content-type, content-digest |
| HTTP response carrying ISO XML | @status, content-type, content-digest, and authenticated binding to the corresponding request (for example, RFC 9421 request-derived components). |

A signature SHALL have a bounded validity interval, and the receiver SHALL enforce freshness and replay controls. The signing and verification boundary SHALL establish a consistent interpretation of covered components; a proxy SHALL NOT rewrite a covered component and still claim the incoming signature validates the changed representation. Where a gateway verifies a signature before transforming an authorized transmission, the protected internal boundary requirements in Section 3.1 apply.

The existing messageId within the XML is protected by the signed content digest. A separate mandatory HTTP ISO message identifier field is not introduced.

Illustrative request fields (not a cryptographically valid test vector):

```http
POST /iso18626 HTTP/1.1
Host: supplier.example.org
Content-Type: application/xml
Content-Digest: sha-256=:BASE64_DIGEST:
Signature-Input: ill=("@method" "@target-uri" "content-type" "content-digest");created=1798628400;expires=1798628700;keyid="broker-key-01";alg="ecdsa-p256-sha256"
Signature: ill=:BASE64_SIGNATURE:

[ISO 18626 XML, including messageId and agency identifiers]
```

For this illustrative request, the sender signs with its own approved key. The receiver resolves the key using an established trust model and verifies the message signature, digest, sender identity, agency representation and permissions. A valid digest without a valid authorized signature is insufficient.

The common mandatory signature algorithm, credential representation, clock-skew tolerance and exact request/response coverage set SHALL be specified before this profile is finalized (Annex B). The example algorithm is a candidate, not an exclusive algorithm assignment.

### 5.5 Per-hop and end-to-end integrity

When an authorized broker terminates an incoming security exchange and originates a new ISO transmission, it SHALL verify the inbound exchange and apply the accepted outbound security model using its own authorized technical identity or another explicitly authorized credential.

Under Model B, the outbound message signature authenticates the sender and content of that outbound exchange. It SHALL NOT be described as independent cryptographic proof that an originating institution signed the same content.

An implementation MAY preserve an independently verifiable original signed representation where this is compatible with the exchange and authorized disclosure. End-to-end origin signatures across intermediaries that transform XML or HTTP components are not required by this draft. TLS client authentication MAY supplement Model B but SHALL NOT substitute for required message-signature verification.

## 6 Model C — OpenID Federation (optional)

OpenID Federation 1.0 MAY be used to establish trust between independently operated entities and to support OAuth-based authorization across institutional and network boundaries.

A federation participant MAY publish signed entity configurations and obtain subordinate statements from recognized authorities. A relying entity SHALL validate the relevant trust chain, metadata policy and validity against an independently established trust anchor in accordance with the selected OpenID Federation specification.

An implementation using OpenID Federation with OAuth SHALL also satisfy the applicable requirements of Model A. Where it uses HTTP message signatures, it SHALL satisfy Model B. Federation membership, signed metadata or a federation trust mark SHALL NOT establish authority to act for a particular agency or transaction in the absence of an independently verifiable authorization grant.

OpenID Federation SHALL NOT be required for ISO 18626 conformance. No ISO-specific trust mark vocabulary, common federation operator or mandatory federation enrollment process is introduced.

NOTE — OpenID Federation is a hybrid example of public-key trust establishment and operational token authorization. It is not synonymous with OpenID Connect user sign-in, and its signed entity statements do not inherently sign the XML of an ISO 18626 transaction.

### 6.1 Federation deployment (informative)

PALCI and IDS could operate distinct federation entities and authorization infrastructure, recognizing one or more agreed trust anchors. PALCI's broker discovers and validates IDS metadata, authenticates to the recognized authorization service, and obtains a token for the IDS resource. IDS validates the token and the broker's authority to represent the named requesting institution before processing the Request. Membership and delegation evidence may be distributed across recognized authorities. No common live ILL directory is needed.

Federation trust marks could support future independent attestations of institutional identity, broker eligibility or implementation conformance. These are community development opportunities, not defined ISO 18626 codes or grants of transaction authority.

## 7 Delegated authority and hosted implementations

### 7.1 Representation

An institution MAY operate its own ISO 18626 application or authorize a third party to operate or communicate on its behalf. A technical operator MAY serve multiple institutions and networks from one endpoint and under one technical identity.

The receiving system SHALL establish the represented institution and authorized operations for each exchange. Authentication of a shared application identity SHALL NOT confer authority over all tenants. Separate credentials per institution MAY be used but SHALL NOT be mandatory where equivalent restricted, independently verifiable tenant-specific authorization is implemented.

Where a network itself is the protocol party, its authorization to undertake that role SHALL be established separately from authority to represent an institution in a downstream exchange. The originating requesting institution and actual supplying institution SHALL be identified as required by the broker provisions; their identification SHALL NOT imply that the network has authority to act for them beyond the established relationship.

The authorization model SHALL apply to integrated library systems, dedicated ILL management applications, hosted multi-tenant applications and independently developed services, regardless of vendor.

### 7.2 Evidence of authority

An authorization grant or trusted authorization record SHALL establish the following applicable facts. This table describes required semantics rather than new XML fields or a mandatory serialization.

| Information | Requirement |
|---|---|
| Issuer or approving authority | Independently trusted and authorized to establish the relevant grant. |
| Technical principal | Identifiable client, service or signing principal to which the grant applies. |
| Represented agency | Qualified institutional identifier, or a defined class of institutions whose membership is independently verifiable. |
| Permitted operations | Bound to the relevant requester, supplier, network or transfer responsibilities. |
| Destination and participation scope | Limits, where applicable, to the authorized endpoint, audience, network or tenant. |
| Effective period and status | Validity and revocation or suspension information sufficient to enforce the grant. |
| Delegation restrictions | Whether further representation is permitted and under which conditions; no implicit onward delegation. |
| Grant identity and provenance | Sufficient to distinguish, audit, modify and revoke the grant independently. |

A large broker MAY rely on a verified network-level grant scoped to an authorized membership class rather than maintaining one external credential or bilateral registration per represented library. The recipient SHALL verify that the particular represented institution belongs to the authorized class and that the grant permits the operation. A membership assertion on its own SHALL NOT supply absent authority.

Authorization evidence MAY be conveyed through token claims, trusted authorization records, signed assertions or another interoperable mechanism under the selected security profile. A receiving system SHALL reject unverifiable or expired evidence. The common wire format for portable delegation evidence remains a committee decision.

## 8 Broker and cross-network authorization

The supported routing models are those defined in the broker provisions: direct exchange, hub-and-spoke brokerage, and authorized requester-managed or broker-managed communication with external networks.

An originating requester or its authorized originating broker MAY submit a request to an external network. Each external attempt SHALL be separately authorized. The receiving network MAY communicate with authorized participating suppliers within its domain; it SHALL NOT assume authority to forward the fulfillment request to another independent external network on its own initiative. Further external attempts remain the responsibility of the authorized originating routing function. Network membership, federation trust, possession of an access token, or access to another network's endpoint SHALL NOT establish additional routing authority.

A known individual supplier within a network MAY be addressed under the applicable agreed authority. Authority to submit a request to a network generally SHALL NOT be assumed to authorize every institution-specific destination or substitution. The actual routing responsibility and allowed destination SHALL be respected.

Use of a technical host, security gateway or external request-management application SHALL NOT, by itself, constitute another resource-sharing network hop. The distinction is whether an independently administered network assumes supplier-selection or fulfillment responsibility. Depth of a cryptographic trust chain SHALL NOT be interpreted as depth of the permitted supplier-routing path.

Omission of supplierReviewInfo or reportedStatusInfo under an opaque or partially transparent brokerage policy SHALL NOT relax identity, authorization or trust obligations. A scoped notification, inquiry or response SHALL NOT confer authority to modify another agency's transaction.

### 8.1 TransferRequest

Authentication of a transfer participant and authority to submit a TransferRequest SHALL be established using the same security requirements. Acceptance of a transfer under the TransferRequest provisions is a business management hand-off, not an implicit grant of unrestricted cross-network representation.

A receiving system that accepts a transfer SHALL possess independently verified authority for any subsequent dealings with suppliers on the originating institution's behalf. A transferred request's identifiers and correlations SHALL retain their meanings. The originating system SHALL be authorized only for those post-transfer messages and events permitted by the agreed transfer workflow. Authentication of an originating system SHALL NOT restore management authority after an accepted transfer.

## 9 Credential lifecycle, replay protection and audit

Credentials, identifier mappings, network participation and grants of authority SHALL be capable of independent renewal, suspension and revocation. Rotation of a technical key SHALL NOT change transaction identifiers, message identifiers or business state.

A recipient SHALL apply defined validity and freshness checks to credentials and authorization evidence. It MAY cache independently verified evidence within its applicable validity and freshness policy. Cached material SHALL NOT be accepted beyond its permitted lifetime or where known revocation invalidates it. Where current verification is required but cannot be completed, the receiver SHALL NOT admit the operation to business processing. No always-online central directory is required.

Implementations SHOULD support orderly credential rotation and replacement of an authorized technical client without interrupting unrelated agency participation. Changing vendors or losing a network membership SHALL NOT itself cancel an open loan. Continued communication SHALL require valid replacement authority and preserve established transaction correlation.

The receiving system SHALL retain sufficient security audit information to associate a verified technical principal, represented agency, authorization decision, message correlation and applicable exchange with an accepted or rejected operation. The retention period and protected audit storage are matters for implementation and applicable policy. Access tokens, client secrets, private keys, security codes and sensitive proof material SHALL NOT be written to ordinary diagnostic logs or disclosed to unauthorized parties.

## 10 Security failures and the application boundary

A failure to authenticate or authorize a message SHALL prevent its admission to ISO 18626 business processing. The receiving implementation SHALL NOT create or mutate a business transaction, apply a condition, dispatch material, alter financial state, or generate an ISO business confirmation as a consequence of rejecting the security checks.

Where a security failure occurs before an HTTP exchange can safely be established, the connection SHALL be rejected without an ISO response. Where an HTTP response can safely be returned, the applicable HTTP and security-profile requirements SHALL govern the response.

| Circumstance | Outcome |
|---|---|
| TLS negotiation or endpoint authentication failure | Reject the connection; no ISO response. |
| Missing, invalid, expired or unverifiable authentication credential, including invalid message signature or digest | Reject the exchange; HTTP 401 where applicable, with authentication challenge information as required by the chosen HTTP authentication profile. |
| Authenticated sender without authority for the agency, destination, operation or transaction | Reject with HTTP 403 where applicable. |
| Temporary security infrastructure failure preventing verification | Reject or return an appropriate temporary HTTP service failure (e.g., 503); no business processing. |
| Authenticated and authorized sender submits an invalid ISO message or lifecycle operation | Apply the ISO 18626 error and confirmation rules. |
| Authenticated and authorized supplier cannot fulfill a request | Apply business outcomes such as Unfilled under the relevant workflow. |

OAuth bearer-token errors SHALL follow RFC 6750 where applicable. Security error details SHALL NOT reveal credentials, unauthorized transaction existence, patron details or confidential partner information. A safe transport-level rejection SHALL NOT be interpreted as an ISO business rejection, a business acknowledgment or an authoritative fulfillment status.

An implementation MAY record a local operator alert or security log entry. This standard introduces no Error, AuthenticationFailed or AuthorizationFailed transaction state. An unsuccessful security exchange SHALL NOT change the last established business state.

NOTE — An HTTP failure or missing response does not necessarily prove that an earlier transmission was not processed. Retransmission and reconciliation of uncertain outcomes SHALL follow the common message correlation and confirmation contract, rather than inventing a transaction state in response to a transport incident.

## 11 Implementer profile integration

An implementer profile SHALL identify the security models and mechanisms supported when sending and accepted when receiving, together with the applicable requirements for a particular endpoint. Hosted or network services MAY publish shared infrastructure capabilities and institution- or network-specific restrictions. A reader SHALL be able to determine the applicable policy for the intended protocol party and exchange.

The following information is required or relevant to security discovery. This section defines the semantics to be carried into the implementer profile sprint, not the proposed XML element names or profile retrieval mechanism.

| Information | Applicability |
|---|---|
| Supported and accepted models, including required combinations | Mandatory for all implementations. |
| Protected endpoint and applicable security policy | Mandatory for receiving services. |
| Trusted metadata discovery mechanism and/or established enrollment process | Mandatory where required to establish a secure exchange. |
| OAuth grant, client-authentication and token types; issuer/resource metadata; expected token lifetime and audience policy | Conditional on OAuth support. |
| PKI trust arrangements, credential formats, signature algorithms, signature policy and credential-resolution information | Conditional on PKI support. |
| Verification status and freshness mechanisms | As applicable to the accepted trust model. |
| Federation support and relevant published metadata | Conditional on optional OpenID Federation support. |
| Agency and network representation, multi-tenant restrictions and authorization requirements | As applicable to the institution or network. |
| Security-related extension requirements and contact for security enrollment/troubleshooting | Optional or conditional on the selected integration. |

Profile data SHALL NOT expose private credentials, access tokens or confidential trust material. A discovered profile SHALL NOT establish trust or confer authorization solely by assertion. Authenticated discovery or independently established configuration SHALL be used where the information controls security decisions. Security policy SHALL NOT be silently relaxed on receipt of unavailable, unverifiable or conflicting profile metadata.

The profile MAY describe supported actions and service capabilities separately from authorization requirements. Capability discovery and security enrollment SHALL NOT be interpreted as confirmation that a specific request is authorized or can be fulfilled.

## 12 Conformance and schema implications

Conformance SHALL include the common requirements of Sections 1–3 and 7–11 and the requirements of each claimed security model. The baseline sending obligation applies to Models A and B; the baseline receiving obligation permits either or both. Model C is optional.

The choice of transport security model SHALL NOT alter the ISO 18626 business message structure, fulfillment state machine, conditional-proposal semantics, financial state, transfer correlation or agency identification rules. The common message correlation and extension provisions remain applicable. No security token, certificate, signature, new business status or security-specific transaction identifier is added to the transaction-message XSD by this amendment.

The implementer profile will require security capability and discovery information. That work is separate from this amendment's transaction-message XSD. Structural schema validation alone SHALL NOT establish security conformance.

### 12.1 Minimum conformance scenarios

| Test | Expected result |
|---|---|
| Direct exchange using a recognized OAuth token and authorized agency | Admit to business processing. |
| Direct exchange using independently verified bilateral PKI keys | Verify signature and digest; admit only when authorized. |
| Directory-based and distributed PKI trust (claimed support) | Verify trusted credential binding and authority without requiring a common online directory for distributed trust. |
| Enterprise gateway with a valid token but untrusted internal identity propagation | Reject unauthorized or bypassed traffic. |
| Self-signed certificate or key published by sender without independent trust | Reject. |
| Valid credentials used to impersonate another agency or tenant | Reject as unauthorized. |
| Valid token intended for another audience | Reject; no ISO business processing. |
| Signature or digest invalid after XML modification | Reject; no ISO business processing. |
| Signed membership evidence lacking operational authority | Reject unauthorized operation. |
| Revoked delegation for one tenant; valid grant for unrelated tenant | Reject the revoked grant; independently evaluate the other grant. |
| Receiver supports only OAuth; sender also supports PKI | Use OAuth under receiver policy. |
| Receiver supports only PKI; sender also supports OAuth | Use PKI under receiver policy. |
| Federated OAuth exchange (where supported) with valid chain but no agency grant | Reject unauthorized operation. |
| Authenticated authorized request with invalid business transition | Handle under ISO business/error rules; no security failure invented. |
| Duplicate logical message using renewed valid credentials | Do not repeat business effect. |
| Conflicting substantive content using an existing messageId | Reject conflicting operation; do not repeat business effect. |
| External receiving network attempts unauthorized onward routing | Reject unauthorized operation. |
| Transferred request; original system attempts to manage conditional negotiation | Reject operation outside original system's authority. |
| Expired credential during open loan | Reject affected exchange; retain loan and financial states. |

The cases are requirements for future implementation conformance tests; they are not reports of completed security integration tests.

## Annex A (informative) — Representative exchanges

The examples below use familiar institutions and networks to illustrate architecture. They are hypothetical and not statements that particular vendors or libraries currently implement the proposed security contracts.

### A.1 Direct agency-to-agency exchange — bilateral PKI

The New School Libraries (US-nnns) and NYU (US-nnu) verify each other's signing credentials through bilateral enrollment. The New School sends a signed Request. NYU verifies the signature, content digest and authority of the sender for the requester role. Its synchronous signed confirmation is correlated to the Request. NYU independently originates a signed SupplyingAgencyMessage for fulfillment. Subsequent requester and supplier messages are authenticated and authorized against the established transaction.

Neither a directory nor OAuth service is required for this exchange. Both implementations remain subject to the baseline sending conformance requirement.

### A.2 Same-network exchange — hosted broker

The New School submits a Request to the PALCI broker under an authorized OAuth relationship. PALCI verifies the requester and its authority. It independently sends to an eligible participating supplier using the supplier's accepted security model, for example PKI. The supplier validates PALCI's own technical identity and independently established authority for the request. Subsequent supplier messages return under separately authorized exchanges.

A single hosted endpoint may serve many PALCI members. Authority over one member does not authorize another member's transaction.

### A.3 Inter-network exchange — supplier initially unknown

The New School's originating PALCI broker submits a Request addressed to IDS as the receiving network. IDS authenticates the PALCI broker and verifies its authority to submit on behalf of The New School; no specific supplying institution need yet be known. IDS performs authorized selection within its own participating suppliers.

IDS may provide supplierReviewInfo and reportedStatusInfo under the agreed transparency policy. The originating requesting institution remains identified. Actual supplying institution information is communicated as required upon fulfillment. Neither transparency nor opacity changes the underlying security requirements.

### A.4 Inter-network exchange — specific supplier addressed

The New School's authorized originating broker submits an exchange directed to a known IDS member using the qualified agency and network identifiers. In addition to verifying the requesting institution's representation, the receiving network validates authority for the named destination. The supplier verifies the authorized incoming technical principal. Return messages and confirmations are correlated on their respective authorized exchanges.

The network SHALL NOT be assumed to have authority to substitute another independent network or to bypass the addressed institution solely because the incoming message was authenticated.

### A.5 Successive external network attempts

The New School's originating routing function attempts fulfillment through Rapido, then PALCI/EZBorrow, then WorldShare. Each previous attempt is conclusively unsuccessful before the originating function initiates another attempt. Each submission is independently authorized for its intended destination. The WorldShare attempt succeeds.

    Originating routing function
        --> Rapido (attempt 1, unsuccessful)
        --> PALCI/EZBorrow (attempt 2, unsuccessful)
        --> WorldShare (attempt 3, fulfilled)

Rapido and PALCI do not relay their unsuccessful requests to the next independent network. The authorized WorldShare transaction remains correlated to its own exchange and participating lender. The earlier networks have no inferred authority to modify it.

### A.6 Shared endpoint and application hand-off

An institution may use a hosted ILLiad instance, ReShare or another request-management application to initiate a request. The application operator authenticates as itself and is authorized for the specific originating institution. A TransferRequest to another authorized service, such as WorldShare, may be accepted before a supplier commitment is established.

Upon acceptance, responsibility for management and negotiation belongs to the receiving system, subject to the transfer provisions. The originating system may continue authorized operational event reporting (e.g., Received or ShippedReturn) and Notification where permitted. Each event is authenticated, authorized and correlated. Neither possession of the origin credentials nor the transfer's request reference confers authority to manage the downstream negotiation.

### A.7 Security rejection versus authorized business outcome

A broker submits an authenticated message with a valid credential but claims to represent an institution for which its delegation has been revoked. The receiver returns a security rejection (HTTP 403 where applicable) and does not process the message.

Separately, an authorized supplier receives an authorized Request but cannot locate the item. The supplier uses the applicable ISO business outcome, not a security error. This distinction keeps technical trust failures independent of the business state model.

## Annex B (informative) — Decisions for committee review

The architecture and conformance direction in Sections 1 and 12 reflect the current drafting decisions: mandatory sending support for OAuth and PKI, receiving support for at least one, optional OpenID Federation, and no mandatory central trust infrastructure. The following details require agreement before the technical profiles are finalized; alternatives are not intended to remain ambiguous in the published interoperability profile.

| ID | Decision | Candidate direction |
|---|---|---|
| AA-01 | Common OAuth client authentication and token interoperability | Evaluate a mandatory asymmetric client-authentication method (e.g., private_key_jwt), interoperable access-token handling, and compatibility with existing enterprise OAuth infrastructure. |
| AA-02 | Sender-constrained OAuth tokens | Evaluate mandatory-to-implement certificate-bound tokens or DPoP; require a common workable approach while distinguishing bearer deployments and the policy for migration. |
| AA-03 | PKI common wire profile | Choose mandatory-to-implement asymmetric algorithm(s), credential representation, RFC 9421 response/request signature coverage, validity and clock-skew bounds. Assess whether sha-256 and ecdsa-p256-sha256 form the common baseline. |
| AA-04 | Portable delegation evidence and discovery | Decide whether a common signed assertion format, token claim profile or equivalent authorization-record mechanism is required; specify how evidence is conveyed or resolved securely. |
| AA-05 | Trust and revocation freshness | Agree minimum acceptable verification/freshness guarantees, revocation and key rollover behavior; do not mandate a single directory or always-online service. |
| AA-06 | End-to-end origin provenance | Decide whether to require preserved original signatures in any defined brokered scenario; the per-hop baseline does not imply end-to-end XML integrity. |
| AA-07 | Legacy XML authentication | Review treatment of requestingAgencyAuthentication/accountId/securityCode in the consolidated XSD and older-version compatibility policy. |
| AA-08 | Implementer profile and enrollment | Define capability codes, issuer/resource discovery, endpoint and agency scoping, supported alternate trust arrangements, and interoperability of registration. |
| AA-09 | Security error interoperability | Complete the HTTP challenge and error-response contract, including PKI challenge choice if required, safe retry and reconciliation; do not introduce a business Error state. |
| AA-10 | Delegation lifecycle and institutional authority | Verify authority to issue agency or membership-based grants, revocation behavior and continuity where a library changes service providers during an open transaction. |

## References

The following external specifications provide the technical basis for the draft. Selection of mandatory interoperable subsets is addressed in Annex B.

- [RFC 6749 — The OAuth 2.0 Authorization Framework](https://www.rfc-editor.org/rfc/rfc6749.html)
- [RFC 6750 — OAuth 2.0 Bearer Token Usage](https://www.rfc-editor.org/rfc/rfc6750.html)
- [RFC 9700 — Best Current Practice for OAuth 2.0 Security](https://www.rfc-editor.org/rfc/rfc9700.html)
- [RFC 8414 — OAuth 2.0 Authorization Server Metadata](https://www.rfc-editor.org/rfc/rfc8414.html)
- [RFC 9728 — OAuth 2.0 Protected Resource Metadata](https://www.rfc-editor.org/rfc/rfc9728.html)
- [RFC 7523 — JWT Profile for OAuth 2.0 Client Authentication and Authorization Grants](https://www.rfc-editor.org/rfc/rfc7523.html)
- [RFC 7662 — OAuth 2.0 Token Introspection](https://www.rfc-editor.org/rfc/rfc7662.html)
- [RFC 9068 — JWT Profile for OAuth 2.0 Access Tokens](https://www.rfc-editor.org/rfc/rfc9068.html)
- [RFC 8705 — OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens](https://www.rfc-editor.org/rfc/rfc8705.html)
- [RFC 9449 — OAuth 2.0 Demonstrating Proof of Possession (DPoP)](https://www.rfc-editor.org/rfc/rfc9449.html)
- [RFC 5280 — Internet X.509 Public Key Infrastructure Certificate and CRL Profile](https://www.rfc-editor.org/rfc/rfc5280.html)
- [RFC 7517 — JSON Web Key (JWK)](https://www.rfc-editor.org/rfc/rfc7517.html)
- [RFC 9421 — HTTP Message Signatures](https://www.rfc-editor.org/rfc/rfc9421.html)
- [RFC 9530 — Digest Fields](https://www.rfc-editor.org/rfc/rfc9530.html)
- [OpenID Federation 1.0 (final)](https://openid.net/specs/openid-federation-1_0-final.html)
- [Microsoft identity platform — OAuth 2.0 client credentials flow](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-client-creds-grant-flow)

### Draft provenance

This consolidated proposal supersedes the separate drafting discussions in:

- ISO18626 and authentication_2024.docx — July 2024 working group baseline.
- ISO_Authentication and Authorization_Oauth.docx — federated OAuth proposal.
- ISO_Authentication and Authorization_PKI.docx — directory-backed PKI proposal.

It incorporates the December 2026 drafting decisions on enterprise authorization services, bilateral and distributed PKI, optional OpenID Federation, namespace-qualified agency identity, brokered exchange, transfer management hand-off and security/application separation. It is a draft for committee review, not published ISO text.
