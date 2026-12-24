#!/usr/bin/env python3
"""Build C, C++ or Go source into a 64-bit Windows .exe and zip it with a readme."""
import argparse, hashlib, os, pathlib, shutil, subprocess, sys, tempfile, zipfile

p = argparse.ArgumentParser()
p.add_argument("sources", nargs="+")
p.add_argument("-o", "--name", required=True)
p.add_argument("--gui", action="store_true")
p.add_argument("--icon", help=".ico file (C/C++ only)")
p.add_argument("--version", default="1.0.0", help="x.y.z, stored in the file properties (C/C++ only)")
p.add_argument("-l", "--lib", action="append", default=[])
a = p.parse_args()

out = pathlib.Path(a.name + ".exe").resolve()
ext = pathlib.Path(a.sources[0]).suffix.lower()

if ext == ".go":
    env = dict(os.environ, GOOS="windows", GOARCH="amd64", CGO_ENABLED="0")
    flags = "-s -w" + (" -H=windowsgui" if a.gui else "")
    cmd = ["go", "build", "-ldflags", flags, "-o", str(out), *a.sources]
elif ext in (".c", ".cpp", ".cc"):
    try:
        import ziglang  # noqa: F401
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--break-system-packages", "-q", "ziglang"])
    cmd = [sys.executable, "-m", "ziglang", "cc" if ext == ".c" else "c++",
           "-target", "x86_64-windows-gnu", "-O2", "-s", *a.sources, "-o", str(out)]
    if a.gui:
        cmd.append("-Wl,--subsystem,windows")
    cmd += ["-l" + x for x in a.lib]
    # Embed version details and an optional icon
    tmp = pathlib.Path(tempfile.mkdtemp())
    nums = ",".join((a.version.split(".") + ["0"] * 4)[:4])
    rc = ""
    if a.icon:
        shutil.copy(a.icon, tmp / "app.ico")
        rc += '1 ICON "app.ico"\n'
    rc += (f'1 VERSIONINFO\nFILEVERSION {nums}\nPRODUCTVERSION {nums}\nBEGIN\n'
           'BLOCK "StringFileInfo"\nBEGIN\nBLOCK "040904b0"\nBEGIN\n'
           f'VALUE "ProductName", "{a.name}"\nVALUE "FileVersion", "{a.version}"\n'
           'END\nEND\nBLOCK "VarFileInfo"\nBEGIN\nVALUE "Translation", 0x409, 1200\nEND\nEND\n')
    (tmp / "app.rc").write_text(rc)
    subprocess.check_call([sys.executable, "-m", "ziglang", "rc", "app.rc", "app.res"], cwd=tmp)
    cmd.append(str(tmp / "app.res"))
    env = None
else:
    sys.exit("Unsupported source type: " + ext)

subprocess.check_call(cmd, env=env)
if out.read_bytes()[:2] != b"MZ":
    sys.exit("Build did not produce a Windows executable")

readme = (f"{out.name}\n\n1. Extract this zip.\n2. Double-click {out.name}.\n"
          "3. This program is unsigned, so Windows may show a SmartScreen warning.\n"
          "   Continue only if you trust where it came from.\n")
with zipfile.ZipFile(a.name + ".zip", "w", zipfile.ZIP_DEFLATED) as z:
    z.write(out, out.name)
    z.writestr("README.txt", readme)
print("Built", out.name, "and", a.name + ".zip")
print("SHA-256", hashlib.sha256(out.read_bytes()).hexdigest())
