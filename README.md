# Moving Pictures for MediaPortal 1.39

## Original project

- Original repository: https://github.com/damienhaynes/moving-pictures
- Original author(s): The Moving Pictures team (Army of Darkness, fforde, JohnGalt and contributors); maintainer Damien Haynes (ltfearme)
- Licence: GNU General Public License v3.0 (stated in AssemblyInfo.cs; no standalone LICENSE file upstream).
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

Moving Pictures is a movies plug-in for MediaPortal: it watches folders, adds
movie files automatically, fetches metadata, covers and fanart, and presents the
collection in a focused movie interface.

This repository is an **unofficial port for MediaPortal 1.39 (x86 + x64)** of the
upstream `Mediaportal-Plugin-Team/moving-pictures` 1.9.7.249 (commit `244f8f7`,
28 December 2026), based on `damienhaynes/moving-pictures`.

## Version and package

| Item | Value |
|---|---|
| Version | **1.9.7.250** (synced to upstream 1.9.7.249) |
| Package | `dist/MovingPictures-1.9.7.250-MP139.mpe1` - 45 payload files, 0.94 MB |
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
- NuGet restore (`MediaInfo.Native` 21.9.1, `MediaInfo.Wrapper` 21.9.3,
  `System.ValueTuple` 4.5.0) is required before building.
- 1.9.7.250: synced to upstream 1.9.7.249 (commit `244f8f7`): MediaPortal 1.39
  compatibility and refreshed .NET dependencies, FanartHandler support, watched
  history menu, filmtipset.se scraper update, delete backdrop with movie, and
  updated Titan skin layouts. The port keeps its AnyCPU build, skin-less package
  identity and packaging scripts; upstream GitHub automation files are not
  duplicated (the port keeps `validate.yml`).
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
| Build AnyCPU against 1.39 | Release build, 0 errors (MSBuild, Build Tools 18) |
| Preflight x64 / x86 | MPE1 preflight PASS on both 1.39 targets (45 payload files) |
| Client x64 | audit harness P0-P3 pass (`window: mediaportal.plugins.movingpictures.mainui.movingpicturesgui init`) |

## Building and packaging

```
nuget restore MovingPictures/packages.config -OutputDirectory packages
msbuild MovingPictures/MovingPictures.csproj /t:Rebuild /p:Configuration=Release /p:Platform=AnyCPU
python tools/build_mpe1.py --config packaging/mpe1.json --output dist/MovingPictures-1.9.7.250-MP139.mpe1
python tools/verify_mpe1.py dist/MovingPictures-1.9.7.250-MP139.mpe1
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
