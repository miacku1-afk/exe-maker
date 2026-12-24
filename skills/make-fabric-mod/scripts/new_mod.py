#!/usr/bin/env python3
"""Create a Fabric mod project (Minecraft 26.1+) modelled on Fabric's official example mod."""
import argparse, json, pathlib, re, sys

p = argparse.ArgumentParser()
p.add_argument("modid")
p.add_argument("--name")
p.add_argument("--minecraft", default="26.4.1")
p.add_argument("--loader", default="0.20.1")
p.add_argument("--api", default="0.170.0+26.4.1")
p.add_argument("--loom", default="1.20-SNAPSHOT")
p.add_argument("--gradle", default="9.9.4")
a = p.parse_args()
if not re.fullmatch(r"[a-z][a-z0-9_]{1,63}", a.modid):
    sys.exit("Mod id: lowercase letters, digits and _, starting with a letter")
if a.api == "0.170.0+26.4.1" and a.minecraft != "26.4.1":
    sys.exit("Pass --api (and check --loader) for this Minecraft version")
name = a.name or a.modid
root = pathlib.Path(a.modid)
cls = "".join(w.title() for w in a.modid.split("_")) + "Mod"

def write(path, text):
    f = root / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text)

write("settings.gradle", f"""pluginManagement {{
    repositories {{
        maven {{ url = 'https://maven.fabricmc.net/' }}
        mavenCentral()
        gradlePluginPortal()
    }}
}}
rootProject.name = '{a.modid}'
""")
write("gradle.properties", f"""org.gradle.jvmargs=-Xmx1G
minecraft_version={a.minecraft}
loader_version={a.loader}
loom_version={a.loom}
fabric_api_version={a.api}
version=1.0.0
group=com.example
""")
write("build.gradle", """plugins {
    id 'net.fabricmc.fabric-loom' version "${loom_version}"
}
dependencies {
    minecraft "com.mojang:minecraft:${project.minecraft_version}"
    implementation "net.fabricmc:fabric-loader:${project.loader_version}"
    implementation "net.fabricmc.fabric-api:fabric-api:${project.fabric_api_version}"
}
processResources {
    def version = project.version
    inputs.property "version", version
    filesMatching("fabric.mod.json") { expand "version": version }
}
tasks.withType(JavaCompile).configureEach { it.options.release = 25 }
""")
write("src/main/resources/fabric.mod.json", json.dumps({
    "schemaVersion": 1, "id": a.modid, "version": "${version}", "name": name,
    "environment": "*", "entrypoints": {"main": [f"com.example.{cls}"]},
    "depends": {"fabricloader": f">={a.loader}", "minecraft": f"~{a.minecraft}",
                "java": ">=25", "fabric-api": "*"}}, indent=2))
write(f"src/main/java/com/example/{cls}.java", f"""package com.example;

import net.fabricmc.api.ModInitializer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class {cls} implements ModInitializer {{
    public static final Logger LOGGER = LoggerFactory.getLogger("{a.modid}");

    @Override
    public void onInitialize() {{
        LOGGER.info("{a.modid} loaded");
    }}
}}
""")
write(".github/workflows/build.yml", f"""name: build
on: [push, workflow_dispatch]
jobs:
  build:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-java@v5
        with:
          java-version: '25'
          distribution: 'microsoft'
      - uses: gradle/actions/setup-gradle@v5
        with:
          gradle-version: '{a.gradle}'
      - run: gradle build
      - uses: actions/upload-artifact@v7
        with:
          name: mod
          path: build/libs/
""")
write("README.md", f"""# {name}

## Get the .jar without installing anything
1. Create a free GitHub account and a new repository.
2. Upload everything in this folder, including the .github folder.
3. Open the Actions tab and wait for the build to finish.
4. Open the finished run and download "mod". Unzip it to get the .jar.

## Play
1. Install Fabric Loader for Minecraft {a.minecraft} from https://fabricmc.net/use
2. Put the .jar and Fabric API into your .minecraft/mods folder.
3. Start the Fabric profile.
""")
print("Created", root)
