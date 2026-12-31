# Extension error handling

**ISO 18626:2027 — Working draft v0.2, 30 December 2026**

**Status:** Proposed normative text for committee review. This document complements `extensions.md` and `errorHandling.md` and the accompanying candidate XSD and open-code registry. The added classifications and registry mappings remain proposals for committee review.

## 1 Scope

This document specifies the handling and reporting of errors arising from extension identity, version, placement, payload validation and processing.

The use of extensions is optional. Where an extension is present, its core wrapper and declared processing level SHALL be respected. An implementation is not required to support a particular extension merely because it supports the ISO 18626 extension framework.

An extension SHALL NOT override core protocol semantics, security requirements, established transaction obligations or mandatory core validation. An error associated with an extension SHALL NOT independently establish or modify a transaction lifecycle status.

## 2 Validation and processing

### 2.1 Core message validation

The entire XML message SHALL be well-formed. The core XSD SHALL validate the location and structure of each extension wrapper, including its required processingLevel, extensionVersion and single foreign payload root. The non-blank version requirement SHALL also be enforced.

Where core validation fails, the applicable core diagnostic SHALL be reported irrespective of the declared extension processing level. A processing level SHALL NOT exempt a message from core validation. A correlated ISO 18626 ERROR confirmation SHALL be returned only where the recipient can authenticate and authorize the exchange, establish the message identity and safely construct a valid confirmation. Otherwise, applicable transport or security handling SHALL apply.

For example, omission of extensionVersion from the wrapper is a core structural error; an invalid value inside an otherwise well-formed foreign payload is an extension-specific error. A foreign payload containing non-well-formed XML makes the entire XML message non-well-formed.

### 2.2 Extension identification and validation

Each extension SHALL be identified by the namespace URI and local name of its foreign payload root, together with extensionVersion and the applicable message or section context. A namespace prefix is not an extension identifier.

A receiver that interprets an extension SHALL validate it against the appropriate extension contract, including the applicable extension schema where one is defined. A receiver SHALL NOT presume that an unrecognized version is compatible with a supported version. Extension schemas and other validation resources SHALL be obtained through trusted mechanisms; their namespace URIs SHALL NOT be treated as instructions to retrieve or execute untrusted resources.

The receiver SHALL distinguish an unsupported extension, an unsupported version or context, an invalid payload, and a failure to process a supported and validated extension.

### 2.3 Application processing

Successful validation SHALL NOT by itself constitute successful processing. A receiver SHALL determine whether it can perform the extension semantics necessary for the operation being accepted.

Where a mandatory extension cannot be validated or processed, the receiving application SHALL NOT accept the dependent operation. Irreversible side effects SHALL NOT be initiated in reliance on an extension whose required validation or processing has not been established.

Where an optional extension cannot be processed, the receiver SHALL NOT rely on any invalid or unprocessed extension content. Core processing MAY continue only where doing so is safe and consistent with the core protocol and accepted terms.

## 3 Processing levels and confirmation outcomes

The processing level applies independently to each extension instance. It governs extension-specific problems and does not alter core validation.

| Processing level | Extension-specific failure | Severity | Effect on confirmation |
|---|---|---|---|
| `ignore` | The receiver MAY omit interpretation and processing; failed optional processing SHALL NOT affect otherwise valid core processing. | No transmitted diagnostic required. | `OK` if there are no other reportable problems. |
| `bestEffort` | The receiver SHOULD attempt processing supported extensions. If validation or processing cannot be completed, the receiver SHALL report a non-blocking diagnostic and continue where safe. | `WARNING` | `WARNING` if core processing succeeds and no blocking diagnostic exists. |
| `mustUnderstand` | The receiver SHALL validate, understand and process the extension to the extent required for acceptance of the dependent operation. Failure SHALL prevent that acceptance. | `ERROR` | `ERROR`, provided it is established that the requested protocol operation was not applied. |

Where extension processing could have resulted in a side effect whose outcome cannot be established, the receiver SHALL NOT represent the operation as successfully processed or rejected without establishing that outcome. The general confirmation, replay and reconciliation contract applies.

Multiple extensions SHALL be assessed individually. The message-level status SHALL reflect the highest severity present in its diagnostics. An ERROR diagnostic SHALL prevent successful acceptance of the requested protocol operation; successful validation of other extensions SHALL NOT override that failure. A WARNING diagnostic SHALL NOT independently prevent acceptance.

If a message is rejected and the receiver has identified multiple blocking and non-blocking problems, the receiver MAY include all known applicable diagnostics; each reported diagnostic SHALL retain its own severity.

No transmitted INFO, FATAL or INDETERMINATE severity is introduced. The absence of a valid correlated confirmation is an indeterminate communication outcome under the general confirmation contract.

## 4 Diagnostic representation

The common errorData structure SHALL be used for extension diagnostics.

| Element | Occurrence | Extension-specific application |
|---|---|---|
| severity | Mandatory | WARNING or ERROR. |
| errorType | Mandatory | Closed classification. |
| errorCode | Mandatory | Scheme-qualified open code, consistent with errorType. |
| supplyingAgencyId | Optional | Authorized diagnostic supplier attribution, distinct from the header party. |
| supplyingNetworkId | Optional | Applicable authorized network context. |
| errorPath | Conditionally mandatory | QPath identifying the affected extension wrapper, payload, element or attribute where meaningful. |
| errorValue | Optional, nillable | Actual problematic value, or explicit null if an expected value is absent; omission does not assert null. |
| helpText | Mandatory | Human-readable explanation and, where applicable, troubleshooting guidance. |
| profileRef | Optional | Applicable profile identity/version in its correct institution or network scope. |
| extensions | Optional | Supplemental diagnostic content using the existing extension framework where permitted. |

Every message carrying errorData SHALL include inReplyTo in its header or confirmationHeader, identifying the relevant original message within the immediate exchange. Broker attribution SHALL respect transparent and opaque operation and SHALL NOT expose a hidden institution. The errorPath SHALL use the common namespace-qualified path convention defined for diagnostics, including an occurrence index where needed to distinguish repeated extensions. Prefixes SHALL resolve to their namespace URIs in the diagnostic message. The path SHALL identify the original message location; it is not an executable XPath expression.

The helpText SHALL NOT be required to establish the machine-readable semantics of the diagnostic. Applications SHALL NOT echo credentials, tokens, patron information or other values whose disclosure is unauthorized. A missing or withheld diagnostic value SHALL NOT be confused with a literal empty value or an explicit null.

An unrecognized open errorCode SHALL NOT invalidate an otherwise valid confirmation. The receiving implementation SHALL retain interpretation of the closed errorType and severity, and MAY display helpText.

The absence of profileRef SHALL NOT compromise diagnostic validity. Implementations MAY retrieve the applicable profile for diagnostic or compatibility discovery; profile cache management remains outside the scope of the standard.

## 5 Candidate open codes

The following candidate registry entries illustrate the relationship between the closed error classification and more specific extension diagnostics. The registry SHALL identify the parent closed type for each standardized open code. Severity is determined by processing level and context, not solely by the open code.

| Closed errorType | Open errorCode | Definition | Recommended help text |
|---|---|---|---|
| UnsupportedExtension | UnknownExtension | The payload root identity is not recognized or supported. | Verify that the recipient supports this extension's namespace and root element. |
| UnsupportedExtension | UnsupportedExtensionVersion | The extension identity is recognized but its declared version is not supported. | Verify the supported extension version or retrieve the applicable implementer profile. |
| UnsupportedExtension | UnsupportedExtensionContext | The extension is recognized but not supported in the message or section in which it occurs. | Verify the permitted message and section for this extension. |
| InvalidExtension | InvalidExtensionPayload | The payload fails the applicable extension contract or schema validation. | Verify the payload against the applicable extension specification and schema. |
| InvalidDataValue | InvalidExtensionValue | An individual value in a recognized extension payload is semantically invalid. | Verify the indicated value against the extension's data requirements. |
| MissingRequiredData | MissingRequiredExtension | An extension required for acceptance by the applicable protocol or established exchange requirements is absent. | Verify the applicable requirements and supply the required extension. |
| ProcessingFailure | ExtensionValidatorUnavailable | The applicable extension validation resource is unavailable, so validity cannot be established. | Verify the configured extension schema or validation service. |
| ProcessingFailure | ExtensionProcessingFailed | A supported extension could not be processed successfully. | Review the extension-specific diagnostic or contact the responsible implementation operator. |
| BadlyFormedMessage | InvalidExtensionWrapper | The core extension wrapper is invalid. | Verify extension placement, required wrapper elements and the single foreign payload root. |
| AuthorizationFailure | UnauthorizedExtensionOperation | The authenticated party is not authorized to invoke an operation represented by the extension. | Verify the sender's permitted operations and applicable authorization arrangements. |

Authorization diagnostics SHALL only be disclosed to an authenticated and trusted party where disclosure is itself authorized. Security failures SHALL NOT be downgraded on the basis of an extension's processing level.

**Review item:** InvalidExtension is a proposed additional closed type (in addition to the seventeen previously identified candidates). It distinguishes failure of the extension-specific structural contract from a malformed core message and from an unsupported extension. The committee MAY instead consolidate this classification into the general data-validation categories; the registry mappings would then need to be relocated consistently. The candidate XSD includes InvalidExtension pending committee approval.

## 6 Diagnostic extensions and confirmation processing

Supplementary diagnostic extensions SHALL NOT override severity, errorType, errorCode, helpText or the message-level confirmation outcome. The core diagnostic SHALL remain interpretable without the supplementary extension.

Diagnostic-only extensions within errorData and extensions carried on a confirmation SHALL NOT declare mustUnderstand. The receiver of such a nonconforming extension SHALL NOT execute it and SHALL continue processing the otherwise valid core diagnostic or confirmation. An unsupported or invalid supplementary diagnostic extension SHALL NOT invalidate an otherwise valid core confirmation, alter its outcome, or give rise to a confirmation of a confirmation. The receiver MAY make the problem available locally for practitioner attention. This rule does not change the processing requirements of ordinary business-message extensions. The common wrapper remains structurally valid so that an otherwise valid acknowledgement is not lost solely because of the processing-level designation.

An implementation that cannot interpret optional supplementary diagnostic content SHALL use the core diagnostic and MAY make the local problem available for practitioner attention.

## 7 Informative examples

Examples show candidate diagnostic fragments, not complete confirmation messages. Namespace URIs and QPaths are illustrative; all referenced extensions use fictional contracts.

### 7.1 Unsupported best-effort extension

An otherwise valid request includes an optional environmental metadata extension with processingLevel bestEffort. The application does not support the extension. The confirmation has messageStatus WARNING.

~~~xml
<errorData xmlns="http://illtransactions.org/2027/iso18626"
           xmlns:ill="http://illtransactions.org/2027/iso18626"
           xmlns:ei="https://example.org/extensions/environmental-impact">
    <severity>WARNING</severity>
    <errorType>UnsupportedExtension</errorType>
    <errorCode>UnknownExtension</errorCode>
    <errorPath>/ill:request/ill:extensions/ill:extension[1]/ei:EnvironmentalImpact</errorPath>
    <helpText>The environmental metadata extension is unsupported. The request was accepted without it.</helpText>
</errorData>
~~~

### 7.2 Unsupported mandatory routing extension

A request contains a routing extension with processingLevel mustUnderstand. The recipient recognizes the root but does not support version 2.0. The confirmation has messageStatus ERROR and no dependent operation is applied.

~~~xml
<errorData xmlns="http://illtransactions.org/2027/iso18626"
           xmlns:ill="http://illtransactions.org/2027/iso18626">
    <severity>ERROR</severity>
    <errorType>UnsupportedExtension</errorType>
    <errorCode>UnsupportedExtensionVersion</errorCode>
    <errorPath>/ill:request/ill:extensions/ill:extension[2]/ill:extensionVersion</errorPath>
    <errorValue>2.0</errorValue>
    <helpText>The routing extension version is unsupported. Verify the applicable profile before submitting a corrected message.</helpText>
</errorData>
~~~

### 7.3 Missing required extension

An established acceptance requirement for the target implementation requires a routing extension. It was not supplied. No extension-specific processing level could be read because no such instance exists. The requirement for acceptance determines the blocking outcome.

~~~xml
<errorData xmlns="http://illtransactions.org/2027/iso18626"
           xmlns:ill="http://illtransactions.org/2027/iso18626"
           xmlns:vendor="https://example.org/extensions/routing"
           xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
    <severity>ERROR</severity>
    <errorType>MissingRequiredData</errorType>
    <errorCode>MissingRequiredExtension</errorCode>
    <errorPath>/ill:request/ill:extensions/ill:extension/vendor:RoutingInfo</errorPath>
    <errorValue xsi:nil="true"/>
    <helpText>The required target routing extension was not supplied. Supply the extension identified in the applicable acceptance requirements.</helpText>
</errorData>
~~~

A requirement declared only for automation, rather than acceptance, SHALL NOT be treated as a mandatory rejection solely because automation is unavailable.

## Annex A (informative) — Consolidation and review

The final error-handling amendment should align Sections 4.1 and 6 of extensions.md with the agreed WARNING and ERROR severities, the confirmation aggregation rule, and the common errorData structure. The older INFO/WARN/FATAL terminology should not be used as transmitted ISO 18626 codes. Existing optionality, expanded-name identity, version rules and core/payload validation separation should be preserved.

Outstanding committee review:
- Confirm the additional InvalidExtension closed classification and candidate open-code mappings.
- Review the common QPath and optional profileRef convention in errorHandling.md.
- Align the earlier extensions.md at consolidation. Ordinary business extension behavior is retained.

The mandatory correlation and diagnostic-only mustUnderstand restriction are incorporated in this draft. The companion candidate XSD supports common diagnostics and the registry candidate records parent-type metadata and help text. The example fragments use the 2027 namespace; complete envelopes and tests are supplied separately.
