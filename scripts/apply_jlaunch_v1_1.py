from pathlib import Path
import re

manifest = Path("app_pojavlauncher/src/main/AndroidManifest.xml")
xml = manifest.read_text()
for activity in ("TestStorageActivity", "LauncherActivity"):
    pattern = rf'(<activity\s+[^>]*android:name="\.{activity}"[^>]*?)(\s*/?>)'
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
g, count = re.subn(r'versionName\s+getVersionName\(\)', 'versionName "1.2-beta"', g, count=1)
if count != 1:
    raise SystemExit("Could not safely set app versionName to 1.2-beta")
gradle.write_text(g)

# Enable local/offline account creation without requiring an existing Microsoft account.
local_login = Path("app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/fragments/LocalLoginFragment.java")
ll = local_login.read_text()
ll = ll.replace("import static net.kdt.pojavlaunch.Tools.hasOnlineProfile;\n\n", "")
ll = ll.replace("""        // This is overkill but meh
        if (!hasOnlineProfile()){
            Tools.swapFragment(requireActivity(), MainMenuFragment.class, MainMenuFragment.TAG, null);
        }
""", "")
local_login.write_text(ll)

auth_select = Path("app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/fragments/SelectAuthFragment.java")
auth = auth_select.read_text()
auth = auth.replace("import static net.kdt.pojavlaunch.Tools.hasNoOnlineProfileDialog;\n\n", "")
auth = auth.replace('mLocalButton.setOnClickListener(v -> hasNoOnlineProfileDialog(requireActivity(), () -> Tools.swapFragment(requireActivity(), LocalLoginFragment.class, LocalLoginFragment.TAG, null)));',
                    'mLocalButton.setOnClickListener(v -> Tools.swapFragment(requireActivity(), LocalLoginFragment.class, LocalLoginFragment.TAG, null));')
auth_select.write_text(auth)

# Preserve the upstream complete version catalogue and installed profile discovery.
# The upstream launcher already handles the available release/snapshot entries.
# Do not rewrite predicates by brittle string substitution.
version_adapter = Path("app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/profiles/VersionListAdapter.java")
if not version_adapter.exists():
    raise SystemExit("VersionListAdapter.java was not found")

# The upstream engine owns profile validation and launch compatibility.
# No 1.8.1-only launch guard is inserted or expected here.
