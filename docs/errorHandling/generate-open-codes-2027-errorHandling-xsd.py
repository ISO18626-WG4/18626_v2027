#!/usr/bin/env python3
"""Generate the draft 2027 example value XSD from its validated XML registry.
Requires lxml. Keep the XML, registry XSD and this script in the same folder.
No generated schema is a dependency of the ISO 18626 message schema.
"""
from pathlib import Path
from copy import deepcopy
from lxml import etree as E
import sys
HERE=Path(__file__).resolve().parent
R="https://example.org/iso18626/open-code-registry/sample"
X="http://www.w3.org/2001/XMLSchema"
V="https://example.org/iso18626/open-code-values/2027/sample"
r=lambda n:f"{{{R}}}{n}"
x=lambda n:f"{{{X}}}{n}"

def generate(registry, output):
    doc=E.parse(str(registry))
    E.XMLSchema(E.parse(str(HERE/"openCodes-2027-errorHandling-registry.xsd"))).assertValid(doc)
    root=doc.getroot()
    s=E.Element(x("schema"),nsmap={"xs":X,"oc":V},targetNamespace=V,elementFormDefault="qualified")
    s.append(E.Comment(" Unofficial 2027 discussion draft. Candidate values and scheme URIs require approval. "))
    def note(parent, text):
        E.SubElement(E.SubElement(parent,x("annotation")),x("documentation")).text=text
    note(s,f"Source snapshot: {root.findtext(r('sourceURI'))}; candidate: {root.findtext(r('registryVersion'))}. Default candidate adopts general NZ compliance; alternate and historical types are not the default. Includes the week’s functional proposals; Proposed values are for evaluation, not published ISO codes.")
    tests={}
    def add(name, datatype, codes, explanation):
        if datatype!="xs:string":
            raise ValueError(f"Unhandled value type: {datatype}")
        if not codes or name in tests:
            raise ValueError(f"Missing or duplicate type: {name}")
        vals=[c.findtext(r("value")) for c in codes]
        assert len(vals)==len(set(vals)),name
        tests[name]=vals
        typ=E.SubElement(s,x("simpleType"),name="type_"+name)
        note(typ,explanation)
        restriction=E.SubElement(typ,x("restriction"),base=datatype)
        for code in codes:
            e=E.SubElement(restriction,x("enumeration"),value=code.findtext(r("value")))
            details=[code.findtext(r("description")) or ""]
            parent=code.findtext(r("errorType"))
            help_text=code.findtext(r("helpText"))
            if parent:details.append(f"Parent errorType: {parent}.")
            if help_text:details.append(f"Recommended help text: {help_text}")
            date=code.findtext(r("dateAdded"))
            if date:details.append(f"Source date: {date}.")
            status=code.findtext(r("status"))
            if status:details.append(f"Candidate disposition: {status}.")
            rep=code.findtext(r("replacementValue"))
            if rep:details.append(f"Proposed replacement: {rep}.")
            note(e," ".join(details))
        E.SubElement(s,x("element"),name=name,type="oc:type_"+name)
    for cl in root.find(r("defaultCodeLists")):
        name=cl.get("name"); datatype=cl.findtext(r("dataType")); scheme=cl.findtext(r("scheme"))
        candidate=cl.findtext(r("candidateScheme"))
        all_codes=cl.findall(r("code"))
        current=[c for c in all_codes if c.findtext(r("status"))!="Deprecated"]
        historic=[c for c in all_codes if c.findtext(r("status"))=="Deprecated"]
        add(name,datatype,current,(f"Published baseline scheme: {scheme}." if scheme else "New proposed list; no published baseline scheme.")+
            (f" Proposed candidate scheme URI (not assigned by CILLT): {candidate}." if candidate else ""))
        if historic:
            add(name+"Historical",datatype,historic,f"Historical values from {scheme}; proposed for removal from the candidate default list. Not an exhaustive legacy scheme.")
        for alt in cl.findall(r("alternative")):
            excluded={v.text for v in alt.findall(r("excludeValue"))}
            retained={v.text for v in alt.findall(r("retainValue"))}
            assert not excluded & retained
            actual={c.findtext(r("value")) for c in all_codes}
            assert excluded|retained <= actual
            selected=[]
            for c in all_codes:
                value=c.findtext(r("value"))
                if value in excluded:continue
                if c.findtext(r("status"))=="Deprecated" and value not in retained:continue
                nc=deepcopy(c)
                if value in retained:
                    for tag in ["status","replacementValue","dateDeprecated"]:
                        elem=nc.find(r(tag))
                        if elem is not None:nc.remove(elem)
                selected.append(nc)
            selected.extend(alt.findall(r("code")))
            add(name+alt.get("name")+"Alternative",datatype,selected,
                alt.findtext(r("description"))+" Not part of the preferred candidate default scheme; no alternative scheme URI assigned.")
    reg=root.find(r("registeredAdditions"));groups={}
    if reg is not None:
        for row in reg:
            key=(row.findtext(r("elementName")),row.findtext(r("scheme")),row.findtext(r("dataType")))
            groups.setdefault(key,[]).append(row.find(r("code")))
    for (name,scheme,datatype),codes in groups.items():
        add(name+"Registered",datatype,codes,f"Registered scheme: {scheme}" if scheme else "Registered-only addition. Scheme URI not specified by source.")
    E.indent(s,space="\t")
    E.ElementTree(s).write(str(output),encoding="UTF-8",xml_declaration=True,pretty_print=True)
    validator=E.XMLSchema(E.parse(str(output)))
    def accepts(name,value):
        instance=E.Element(f"{{{V}}}{name}");instance.text=value
        return validator.validate(instance)
    for name,values in tests.items():
        assert all(accepts(name,v) for v in values),name
        assert not accepts(name,"__INVALID_VALUE__"),name
    # Test both mutually exclusive New Zealand options and legacy lookup.
    current="CopyrightCompliance"; alternative="CopyrightComplianceSpecificComplianceAlternative"
    historical="CopyrightComplianceHistorical"
    assert accepts(current,"NZ-CopyrightAct1994")
    assert not any(accepts(current,"NZ-CopyrightActS"+v) for v in ("53","54","55","56"))
    assert all(accepts(alternative,"NZ-CopyrightActS"+v) for v in ("53","54","55","56"))
    assert not accepts(alternative,"NZ-CopyrightAct1994")
    assert all(accepts(historical,"NZ-CopyrightActS"+v) for v in ("54","55"))
    default_count=sum(len(tests[cl.get("name")]) for cl in root.find(r("defaultCodeLists")))
    print(f"Validated {default_count} candidate default values across {len(root.find(r('defaultCodeLists')))} lists, {sum(len(v) for v in groups.values())} registered additions, and separate historical and alternative enumerations.")
    print("Passed positive/negative tests for the general versus specific New Zealand alternatives; all generated enumerations reject an unrelated value.")

if __name__=="__main__":
    generate(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"openCodes-2027-errorHandling.xml",
             Path(sys.argv[2]) if len(sys.argv)>2 else HERE/"openCodes-2027-errorHandling-values.xsd")
