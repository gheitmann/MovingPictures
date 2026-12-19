# Moving Pictures for MediaPortal 1.39

Moving Pictures is a movies plug-in for MediaPortal: it watches folders, adds
movie files automatically, fetches metadata, covers and fanart, and presents the
collection in a focused movie interface.

This repository is an **unofficial port for MediaPortal 1.39 (x86 + x64)** of the
upstream `damienhaynes/moving-pictures` master (last commit 5 September 2020, next
after release 1.8.4.1 of January 2020).

## Version and package

| Item | Value |
|---|---|
| Version | **1.9.0.2** (upstream master; last official release was 1.8.4.1) |
| Package | `dist/MovingPictures-1.9.0.2-MP139.mpe1` - 102 payload files, 2.28 MB |
| Assemblies | `MovingPictures.dll`, `Cornerstone.dll`, `Cornerstone.MP.dll` - all AnyCPU |
| Skin files | Titan plugin files (56 files) and 41 language files |
| Config launcher | `Moving Pictures Config.exe` (upstream `.NET 4` build), copied to `%Base%` |

Install via MediaPortal Configuration -> *Extensions -> File -> Install package*.
Only the Titan skin files are shipped - the skin files for other skins come with
those skins (Titan Extended, aMPed, StreamedMP, ...).

## Changes made for the port

- Target framework .NET Framework 4.7.2, references switched to the MediaPortal
  1.39 assemblies, `PlatformTarget` set to AnyCPU for the three projects
  (`MovingPictures`, `Cornerstone`, `Cornerstone.MP`); the 1.39 and third-party
  runtime assemblies are not shipped, they come from MediaPortal.
- ILMerge step (upstream `External\merge.bat`) run for both builds:
  `CookComputing.XmlRpcV2.dll` merged into `MovingPictures.dll`,
  `Lucene.Net.dll` merged into `Cornerstone.dll`.
- The package dependency on MediaPortal was widened from "1.23 only" to
  "1.4.0.0 - 1.999.999.999, warning only", so the installer does not refuse 1.39.
- NuGet restore (`MediaInfo.Native` / `MediaInfo.Wrapper` 19.4.0) is required
  before building.
- No source code changes.
- 1.9.0.2: the package no longer ships the 241 Titan skin files that belong to
  the stock MediaPortal 1.39 Titan skin (older copies, including
  `references.xml`, overwrote the 1.39 skin and broke Basic Home) and no longer
  installs `NLog.dll` over the MediaPortal 1.39 assembly. The build script
  `tools/convert_xmp2.py` filters both using `packaging/stock_titan_1.39.txt`.
  `MovingPictures.dll` rebuilt at 1.9.0.2 (no source changes).

## Verification

| Check | Result |
|---|---|
| Build x64 / x86 against 1.39 | Release build, 0 errors (MSBuild, Build Tools 18) |
| Client x64 | `PluginManager: '...\MovingPictures.dll' file version: 1.9.0.2`, loaded, 0 errors |
| Client x86 | same, loaded, 0 errors |

## Building and packaging

```
nuget.exe install MovingPictures/packages.config -OutputDirectory packages
msbuild MovingPictures/MovingPictures.csproj /t:Rebuild /p:Configuration=Release /p:Platform=AnyCPU
ilmerge /out:tmp\MovingPictures.dll MovingPictures.dll CookComputing.XmlRpcV2.dll /target:dll /targetplatform:v4
ilmerge /out:tmp\Cornerstone.dll Cornerstone.dll Lucene.Net.dll /target:dll /targetplatform:v4
python tools/convert_xmp2.py Setup/MovingPictures-Native.xmp2 packaging/template.xml 1.9.0.2
MpeIndex packaging/template.xml packaging/indexed.xml
python tools/package.py
```

Origin and licence: see `NOTICE.md`.
