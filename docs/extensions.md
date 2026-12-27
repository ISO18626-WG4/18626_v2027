[link to Extensions Presentation](https://docs.google.com/presentation/d/1Ko6B24uS5HTPA9jrcZoDjNVvZqX3ghlI6LVdBRLcstk/edit?slide=id.p#slide=id.p)

# ISO 18626 Extension Framework (Draft)

This document defines a proposed extension framework for ISO 18626 to support structured, interoperable enhancements without modifying the core standard.

## 1. Purpose

The extension framework enables systems to:

* Exchange additional data beyond the core schema
* Introduce new functionality without breaking compatibility
* Support vendor, consortium, and ISO-defined features
* Ensure forward-compatible message processing

## 2. Core Concepts

### 2.1 Extensions Container

Extensions are carried in an optional container:

```xml
<extensions>
  <extension>...</extension>
</extensions>
```

**Rules:**

- MAY appear at message level  
- MAY appear within specific sections (e.g., `requestedDeliveryInfo`)  
- MUST appear as the **last element** in the containing structure  

---

### 2.2 Extension Element

Each extension is self-contained and namespaced:

```xml
<extension
    namespace="https://illtransactions.org/iso18626/v4/extensions/digital-lending"
    version="1.0"
    process="mustUnderstand">

    <!-- extension payload -->

</extension>
```

**Attributes:**

| Attribute | Description |
|----------|------------|
| `namespace` | Identifies the extension vocabulary (required) |
| `version` | Indicates the extension version (optional) |
| `process` | Defines how the extension must be handled (optional; default = `ignore`) |

Extensions encapsulate structured, namespaced payloads that can be processed independently of the core message.

## 3. Namespace Model

### 3.1 Structure

Namespaces MUST follow this pattern:

```
https://{authority}/iso18626/v4/extensions/{extension-name}
```

ISO-defined extensions use the base namespace URI `https://illtransactions.org/iso18626/v4/extensions/`. The `v4` segment identifies the core protocol version; the extension's own version is identified separately by the `version` attribute. Third-party extensions use their own authority.

### Examples

- `https://illtransactions.org/iso18626/v4/extensions/digital-lending`  
- `https://oclc.org/iso18626/v4/extensions/patron-token`  
- `https://projectreshare.org/iso18626/v4/extensions/network-routing`  

---

### 3.2 Rules

- Namespaces MUST be globally unique  
- Namespaces MUST be stable once published  
- Namespace URIs identify semantics, not schemas  
- Prefixes (e.g., `dl`) are local and not authoritative  
- Namespace URIs SHOULD resolve to documentation  

---

### 3.3 Root Declaration

Extension namespaces SHOULD be declared at the root element. The opening tag below illustrates namespace declarations only; a complete message also requires the version attribute and message content.

```xml
<ISO18626Message
  xmlns="http://illtransactions.org/2013/iso18626"
  xmlns:dl="https://illtransactions.org/iso18626/v4/extensions/digital-lending">
```

---

## 4. Processing Model

### 4.1 Processing Attribute

Each extension defines how it must be handled:

```xml
process="ignore | bestEffort | mustUnderstand"
```

### Definitions

| Value | Meaning |
|------|--------|
| ignore | Receiver MAY ignore the extension |
| bestEffort | Receiver SHOULD process what it can |
| mustUnderstand | Receiver MUST understand or reject the message |

**Default:**

```xml
process="ignore"
```

---

### 4.2 Receiver Behavior

Receivers:

- SHALL identify extensions by **namespace URI**  
- SHALL ignore unknown extensions unless marked `mustUnderstand`  
- SHALL continue processing when safe  

Receivers MUST:

- Reject messages containing unknown extensions marked `mustUnderstand`  

---

## 5. Schema Design

### 5.1 Extension Container Type

```xml
<xs:complexType name="type_extensions">
  <xs:sequence>
    <xs:element name="extension" maxOccurs="unbounded">
      <xs:complexType>
        <xs:sequence>
          <xs:any namespace="##other" processContents="lax"/>
        </xs:sequence>
        <xs:attribute name="namespace" type="xs:anyURI" use="required"/>
        <xs:attribute name="version" type="xs:string" use="optional"/>
        <xs:attribute name="process" type="xs:string" default="ignore"/>
      </xs:complexType>
    </xs:element>
  </xs:sequence>
</xs:complexType>
```

---

### 5.2 Placement

Extensions MUST be explicitly added to message structures:

```xml
<xs:element name="extensions" type="type_extensions" minOccurs="0"/>
```

### Example Structure of extensions section at message level

```
request
 ├── header
 ├── bibliographicInfo
 ├── serviceInfo
 └── extensions
```

### Example Structure of extensions section at section level

```
request
 ├── header
 ├── bibliographicInfo
 ├── serviceInfo
 ├─── serviceType
 └─── extensions (optional, last)
```


## 6. Validation Model

- Core ISO 18626 schema MUST validate independently  
- Extension schemas MAY be used for validation  
- Systems SHALL NOT require extension schema resolution  

Validation is enabled by:

```xml
<xs:any namespace="##other" processContents="lax"/>
```

---

## 7. Example

This extension container illustrates the digital lending payload defined by the example schema in Section 12 and shown on its own in Section 13.

```xml
<extensions xmlns="http://illtransactions.org/2013/iso18626">

  <extension
      namespace="https://illtransactions.org/iso18626/v4/extensions/digital-lending"
      version="1.0"
      process="bestEffort">

    <dl:DigitalLending xmlns:dl="https://illtransactions.org/iso18626/v4/extensions/digital-lending">
      <dl:loanDuration>P14D</dl:loanDuration>
      <dl:renewable>true</dl:renewable>
      <dl:maxRenewals>2</dl:maxRenewals>
      <dl:concurrentUserLimit>1</dl:concurrentUserLimit>
      <dl:waitlist>true</dl:waitlist>
      <dl:accessMode>download</dl:accessMode>
      <dl:format>ePub</dl:format>
      <dl:drmScheme>LCP</dl:drmScheme>
    </dl:DigitalLending>

  </extension>

</extensions>
```

---

## 8. Extension Scope

Extensions MAY be applied at different levels:

| Scope | Example |
|------|--------|
| Message-level | Global transaction metadata |
| Delivery-level | `requestedDeliveryInfo` |
| Other elements | As defined by schema |

**Guidance:**

> Extensions SHOULD be placed at the lowest level that matches their functional scope.

---

## 9. Governance

Each extension SHOULD define:

- Namespace URI  
- Schema (XSD or JSON Schema)  
- Versioning strategy  
- Documentation endpoint  
- Responsible authority  

Proposal: CILLT as Extension registry?

---

## 10. Key Design Principles

- **Loose coupling** — no dependency on shared schemas  
- **Graceful degradation** — unknown extensions ignored  
- **Namespace-driven identity** — not prefix-based  
- **Explicit processing semantics** — via `process` attribute  

---

## 11. Summary

This extension framework enables ISO 18626 to:

- Support new services (digital lending, payments, tracking)  
- Evolve without breaking existing systems  
- Allow independent innovation across vendors and networks  

while maintaining interoperability and predictable behavior.

## 12. Example XSD for Digital Lending

The illustrative extension namespace is `https://illtransactions.org/iso18626/v4/extensions/digital-lending`, consistently used in Sections 3, 7 and 13. The payload root element is `DigitalLending`. This is an example extension schema, not a normative digital lending specification.

```xml
<?xml version="1.0" encoding="UTF-8"?>

<xs:schema
    xmlns:xs="http://www.w3.org/2001/XMLSchema"
    targetNamespace="https://illtransactions.org/iso18626/v4/extensions/digital-lending"
    xmlns:dl="https://illtransactions.org/iso18626/v4/extensions/digital-lending"
    elementFormDefault="qualified"
    attributeFormDefault="unqualified">

    <!-- ========================================= -->
    <!-- ROOT ELEMENT -->
    <!-- ========================================= -->
    <xs:element name="DigitalLending" type="dl:DigitalLendingType"/>

    <!-- ========================================= -->
    <!-- MAIN TYPE -->
    <!-- ========================================= -->
    <xs:complexType name="DigitalLendingType">
        <xs:sequence>

            <!-- Loan duration (ISO 8601 duration, e.g. P14D) -->
            <xs:element name="loanDuration" type="xs:duration"/>

            <!-- Renewable -->
            <xs:element name="renewable" type="xs:boolean"/>

            <!-- Maximum renewals -->
            <xs:element name="maxRenewals" type="xs:nonNegativeInteger" minOccurs="0"/>

            <!-- Concurrent users -->
            <xs:element name="concurrentUserLimit" type="xs:positiveInteger" minOccurs="0"/>

            <!-- Waitlist supported -->
            <xs:element name="waitlist" type="xs:boolean" minOccurs="0"/>

            <!-- Access mode -->
            <xs:element name="accessMode" type="dl:AccessModeType"/>

            <!-- File format -->
            <xs:element name="format" type="dl:FormatType"/>

            <!-- DRM scheme -->
            <xs:element name="drmScheme" type="dl:DrmSchemeType"/>

        </xs:sequence>
    </xs:complexType>

    <!-- ========================================= -->
    <!-- ACCESS MODE -->
    <!-- ========================================= -->
    <xs:simpleType name="AccessModeType">
        <xs:restriction base="xs:string">
            <xs:enumeration value="download"/>
            <xs:enumeration value="browser"/>
            <xs:enumeration value="reader"/>
        </xs:restriction>
    </xs:simpleType>

    <!-- ========================================= -->
    <!-- FORMAT -->
    <!-- ========================================= -->
    <xs:simpleType name="FormatType">
        <xs:restriction base="xs:string">
            <xs:enumeration value="ePub"/>
            <xs:enumeration value="PDF"/>
        </xs:restriction>
    </xs:simpleType>

    <!-- ========================================= -->
    <!-- DRM SCHEME -->
    <!-- ========================================= -->
    <xs:simpleType name="DrmSchemeType">
        <xs:restriction base="xs:string">
            <xs:enumeration value="none"/>
            <xs:enumeration value="LCP"/>
            <xs:enumeration value="ACM"/>
        </xs:restriction>
    </xs:simpleType>

</xs:schema>
```
## 13. Example XML

The following standalone payload conforms to the example XSD in Section 12 and is identical to the payload embedded in the extension container in Section 7.

```xml
<dl:DigitalLending xmlns:dl="https://illtransactions.org/iso18626/v4/extensions/digital-lending">
  <dl:loanDuration>P14D</dl:loanDuration>
  <dl:renewable>true</dl:renewable>
  <dl:maxRenewals>2</dl:maxRenewals>
  <dl:concurrentUserLimit>1</dl:concurrentUserLimit>
  <dl:waitlist>true</dl:waitlist>
  <dl:accessMode>download</dl:accessMode>
  <dl:format>ePub</dl:format>
  <dl:drmScheme>LCP</dl:drmScheme>
</dl:DigitalLending>
```
