# NOTICE

Moving Pictures for MediaPortal 1.39 is an unofficial community port.

## Original project

- Name: Moving Pictures (MediaPortal 1 movies plugin)
- Repository: https://github.com/damienhaynes/moving-pictures
- Basis: upstream `master`, last commit 5 September 2020 (the first commit after
  release 1.8.4.1 of 25 January 2020)
- Authors: the Moving Pictures team (Army of Darkness, fforde, JohnGalt and
  contributors); current maintainer Damien Haynes (ltfearme)
- Licence: GNU General Public License v3 (stated in `MovingPictures/Properties/AssemblyInfo.cs`;
  the upstream repository does not ship a standalone LICENSE file)
- Forum: https://forum.team-mediaportal.com/forums/moving-pictures.284/

## Changes made for this port

1. `MovingPictures`, `Cornerstone` and `Cornerstone.MP` built against the
   MediaPortal 1.39 assemblies with .NET Framework 4.7.2, `PlatformTarget` AnyCPU
   (upstream: x86, .NET 4.0). No source code changes.
2. The upstream ILMerge step (`External\merge.bat`) was run on the outputs:
   `CookComputing.XmlRpcV2.dll` merged into `MovingPictures.dll`,
   `Lucene.Net.dll` merged into `Cornerstone.dll`.
3. The package dependency on MediaPortal was widened to 1.4.0.0 - 1.999.999.999
   (warning only) and the extension metadata regenerated for MediaPortal 1.39.
4. The package installs only the plugin-specific Titan skin files (56); the 241
   upstream Titan base-skin files that exist in MediaPortal 1.39 (including
   `references.xml`) and `NLog.dll` are not copied, so the 1.39 installation is
   not overwritten.

The original code is licensed under GPL v3; this port is distributed under the
same licence.
