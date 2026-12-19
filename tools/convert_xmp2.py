# -*- coding: utf-8 -*-
"""Convert an MPE-Designer .xmp2 into the MpeIndex template schema.

    python convert_xmp2.py <xmp2> <out-template.xml> <M.m.B.R>

Titan skin files that already exist in the MediaPortal 1.39 stock Titan skin
(packaging/stock_titan_1.39.txt) are removed from the TitanSkin group so the
package only installs the plugin-specific skin files and never overwrites the
1.39 base skin.
"""
import os
import sys
import xml.etree.ElementTree as ET

src, out, ver = sys.argv[1], sys.argv[2], sys.argv[3]
ver_tuple = [int(x) for x in ver.split(".")]

root = ET.parse(src).getroot()
print("Children:", [c.tag for c in root])

for tag in ("ProjectSettings", "PluginDependencies", "IsSkin"):
    el = root.find(tag)
    if el is not None:
        root.remove(el)

v = root.find("Version")
if v is not None:
    v.text = "2.0"

# GeneralInfo/Version -> package version
gv = root.find("GeneralInfo/Version")
if gv is None:
    gv = ET.SubElement(root.find("GeneralInfo"), "Version")
for k, val in zip(("Major", "Minor", "Build", "Revision"), ver_tuple):
    e = gv.find(k)
    if e is None:
        e = ET.SubElement(gv, k)
    e.text = str(val)

# Widen the MediaPortal dependency to 1.39: warning only, Skin as before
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

# Drop Titan files that are part of the stock MediaPortal 1.39 Titan skin
exclude_file = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                             "..", "packaging", "stock_titan_1.39.txt"))
removed = 0
if os.path.exists(exclude_file):
    with open(exclude_file, encoding="utf-8") as fh:
        stock = {line.strip().lower() for line in fh if line.strip() and not line.startswith("#")}
    prefix = "%skin%/titan/"
    for g in root.findall("Groups/Items/GroupItem"):
        if g.get("Name") != "TitanSkin":
            continue
        items = g.find("Files/Items")
        if items is None:
            continue
        for item in list(items.findall("FileItem")):
            dest = (item.findtext("DestinationFilename") or "").replace(chr(92), "/").lower()
            if dest.startswith(prefix) and dest[len(prefix):] in stock:
                items.remove(item)
                removed += 1
print("stock Titan files excluded:", removed)

# MediaPortal 1.39 ships its own NLog; do not overwrite %Base%\NLog.dll
dropped_nlog = 0
for g in root.findall("Groups/Items/GroupItem"):
    items = g.find("Files/Items")
    if items is None:
        continue
    for item in list(items.findall("FileItem")):
        dest = (item.findtext("DestinationFilename") or "").replace(chr(92), "/").lower()
        if dest == "%base%/nlog.dll":
            items.remove(item)
            dropped_nlog += 1
print("%Base%/NLog.dll entries dropped:", dropped_nlog)

os.makedirs(os.path.dirname(out), exist_ok=True)
ET.ElementTree(root).write(out, encoding="utf-8", xml_declaration=True)
print("written:", out, os.path.getsize(out))
print("Deps:", [(d.findtext("Type"), d.findtext("WarnOnly")) for d in deps.findall("DependencyItem")])
print("Groups:", [(g.get("Name"), len(g.findall("Files/Items/FileItem")))
                  for g in root.findall("Groups/Items/GroupItem")])
