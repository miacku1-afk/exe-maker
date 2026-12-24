---
name: make-fabric-mod
description: Use when the person asks for a Minecraft Fabric mod or a .jar mod. Creates the project, builds the jar where possible, and delivers it with instructions.
---

# Make a Minecraft Fabric mod

## Steps
1. Find the Minecraft version they play. The script defaults match 26.4.1 (checked 24 December 2026). For any other version, look up matching values at https://fabricmc.net/develop and pass them as options. Versions before 26.1 use a different build setup: follow Fabric's example mod branch for that version instead.
2. Create the project: `python3 <skill folder>/scripts/new_mod.py mymod --name "My Mod"`
3. Write the features in `src/main/java`. Check class and method names against https://docs.fabricmc.net or the example mod. Do not guess them.
4. Build with `gradle build` inside the project (needs Java 25, Gradle 9.9 and access to Fabric and Mojang servers).
5. If it builds, present the .jar from `build/libs` with the file delivery tool.
6. If it cannot build (usually blocked network or older Java), say the jar was NOT built. Zip the project, present the zip, and explain the GitHub build in the project's README. Never rename a zip to .jar or present a jar that did not come from a successful build.
7. Instructions: install Fabric Loader, put the mod and Fabric API in the `mods` folder, start the Fabric profile.

## Limits
Refuse mods that steal accounts or session tokens, open backdoors, download and run hidden code, or damage files.
