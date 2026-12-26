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
| Version | **1.9.1.0** (upstream master; last official release was 1.8.4.1) |
| Package | `dist/MovingPictures-1.9.1.0-MP139.mpe1` - 45 payload files, 0.94 MB |
| Assemblies | `MovingPictures.dll`, `Cornerstone.dll`, `Cornerstone.MP.dll` - all AnyCPU |
| Skin files | none - the plugin layouts live in the skin packages; the package ships 41 language files |
| Config launcher | `Moving Pictures Config.exe` (upstream `.NET 4` build), copied to `%Base%` |

Install via MediaPortal Configuration -> *Extensions -> File -> Install package*.
The package ships only the plugin payload (3 DLLs, the configuration launcher,
41 language files). The MovingPictures skin layouts and media belong to the skin
packages (Titan, DefaultWideHD, aMPed, Apollo, StreamedMP, ...); no `%Skin%`
files are installed by this plugin package since 1.9.1.0.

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
- 1.9.1.0: all `%Skin%` entries removed (the 56 Titan entries of 1.9.0.2 and the
  per-skin fallback layouts of the 1.9.0.3 audit build); the package keeps the
  published identity (`284fc21c-86e3-4346-bf31-9e38c75e0242`) and the 45 payload
  files of 1.9.0.2. Built with `tools/build_mpe1.py` from `packaging/mpe1.json`.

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

<!-- final-verification-screenshots -->
## Screenshots

Curated fullscreen screenshots from the MediaPortal 1.39 end-to-end verification (MovingPictures, x64, 1920x1080, seeded test data):

| Skin | View | Screenshot |
| --- | --- | --- |
| Apollo | Interaction state | ![MovingPictures - Apollo - Interaction state](docs/screenshots/x64-Apollo-interact-02.png) |
| Apollo | Main window | ![MovingPictures - Apollo - Main window](docs/screenshots/x64-Apollo-main-01.png) |
| Ares | Interaction state | ![MovingPictures - Ares - Interaction state](docs/screenshots/x64-Ares-interact-02.png) |
| Ares | Main window | ![MovingPictures - Ares - Main window](docs/screenshots/x64-Ares-main-01.png) |
