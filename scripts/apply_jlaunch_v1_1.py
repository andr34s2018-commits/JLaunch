from pathlib import Path
import re

manifest = Path("app_pojavlauncher/src/main/AndroidManifest.xml")
xml = manifest.read_text()
for activity in ("TestStorageActivity", "LauncherActivity"):
    pattern = rf'(<activity\s+[^>]*android:name="\.{activity}"[^>]*)(>)'
    xml, count = re.subn(
        pattern,
        lambda m: re.sub(r'\s+android:screenOrientation="[^"]+"', '', m.group(1))
                  + ' android:screenOrientation="landscape"' + m.group(2),
        xml, count=1, flags=re.S
    )
    if count != 1:
        raise SystemExit(f"Could not safely set landscape orientation for {activity}")
manifest.write_text(xml)

gradle = Path("app_pojavlauncher/build.gradle")
g = gradle.read_text()
g, count = re.subn(r'versionName\s+getVersionName\(\)', 'versionName "1.1-beta"', g, count=1)
if count != 1:
    raise SystemExit("Could not safely set app versionName to 1.1-beta")
gradle.write_text(g)
