link to presentation: https://docs.google.com/presentation/d/1Ko6B24uS5HTPA9jrcZoDjNVvZqX3ghlI6LVdBRLcstk/edit?slide=id.p#slide=id.p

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
    namespace="https://iso.org/iso18626/ext/digital-lending"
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

