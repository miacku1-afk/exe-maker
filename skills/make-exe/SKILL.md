---
name: make-exe
description: Use when the person asks for a Windows .exe, a runnable Windows program, or an app they can double-click. Builds it and delivers the files with instructions.
---

# Make a Windows .exe

Needs code execution (a shell and file delivery). Without it, say so.

## Steps
1. Work out what the program should do. Ask only if a wrong guess would waste the build.
2. Write it in C or C++ (or Go if Go is installed). Keep it to the Windows API and standard library.
3. For a console program, pause before exit so a double-clicked window stays open.
4. Build with the script in this skill's folder:
   `python3 <skill folder>/scripts/build.py main.c -o MyTool`
   Add `--icon app.ico` and `--version 1.2.0` if wanted (C/C++). Add `--gui` for a windowed program with no console. Add `-l user32` (and so on) for libraries.
5. Test the logic where possible by compiling the same source natively. The .exe itself cannot be run on Linux without Wine, so say whether it was run.
6. Present the .exe itself with the file delivery tool, along with the .zip and the source. If the app refuses the .exe, say so and give the .zip.
7. Offer next features (window, settings file, saving data, icon).
8. Give instructions: how to unzip, how to run, what to type or click, and that the file is unsigned, so Windows SmartScreen may warn.

## Limits
- Refuse malware: anything that steals data or passwords, logs keys, hides itself, persists without the user's knowledge, or damages files.
- Never tell the person to turn off antivirus.
- Never present an untested build as tested.
- Python programs are not supported: this cannot cross-compile them to .exe.
