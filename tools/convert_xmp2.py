# -*- coding: utf-8 -*-
"""Wandelt eine MPE-Designer-.xmp2 in das MpeIndex-Template-Schema um.

    python convert_xmp2.py <xmp2> <out-template.xml> <M.m.B.R>
"""
import os
import sys
import xml.etree.ElementTree as ET

src, out, ver = sys.argv[1], sys.argv[2], sys.argv[3]
ver_tuple = [int(x) for x in ver.split(".")]

root = ET.parse(src).getroot()
print("Kinder:", [c.tag for c in root])

for tag in ("ProjectSettings", "PluginDependencies", "IsSkin"):
    el = root.find(tag)
    if el is not None:
        root.remove(el)

v = root.find("Version")
if v is not None:
    v.text = "2.0"

# GeneralInfo/Version auf unsere Version setzen
gv = root.find("GeneralInfo/Version")
if gv is None:
    gv = ET.SubElement(root.find("GeneralInfo"), "Version")
for k, val in zip(("Major", "Minor", "Build", "Revision"), ver_tuple):
    e = gv.find(k)
    if e is None:
        e = ET.SubElement(gv, k)
    e.text = str(val)

# Abhängigkeiten auf 1.39 weiten: MediaPortal nur Warnung, Skin wie gehabt
deps = root.find("Dependencies/Items")
for d in deps.findall("DependencyItem"):
    typ = (d.findtext("Type") or "").strip()
    mn, mx = d.find("MinVersion"), d.find("MaxVersion")
    if typ == "MediaPortal":
        for e, val in zip(("Major", "Minor", "Build", "Revision"), (1, 4, 0, 0)):
            mn.find(e).text = str(val)
        for e, val in zip(("Major", "Minor", "Build", "Revision"), (1, 999, 999, 999)):
            mx.find(e).text = str(val)
        d.find("WarnOnly").text = "true"
        d.find("Message").text = ("Targets MediaPortal 1.39 (x86 and x64). Other MP1 releases are "
                                  "unverified; continue only if the plugin interface is available.")
    if typ == "Skin":
        d.find("WarnOnly").text = "false"
os.makedirs(os.path.dirname(out), exist_ok=True)
ET.ElementTree(root).write(out, encoding="utf-8", xml_declaration=True)
print("geschrieben:", out, os.path.getsize(out))
print("Deps:", [(d.findtext("Type"), d.findtext("WarnOnly")) for d in deps.findall("DependencyItem")])
print("Gruppen:", [(g.get("Name"), len(g.findall("Files/Items/FileItem")))
                  for g in root.findall("Groups/Items/GroupItem")])
