# exe-maker

A Claude plugin that builds Windows .exe programs and creates Minecraft Fabric mods.

## Install
In Claude, open Plugins, choose Add, then Add marketplace, and enter this repository (owner/repo). Then add exe-maker.

In Claude Code: `/plugin marketplace add owner/repo`, then `/plugin install exe-maker@exe-maker-market`.

## Limits
- Needs code execution. Building .exe files downloads a compiler from PyPI.
- Building Fabric .jar files needs access to Fabric and Mojang servers; otherwise the plugin provides a GitHub Actions build.
- Not an official Mojang or Microsoft product.
