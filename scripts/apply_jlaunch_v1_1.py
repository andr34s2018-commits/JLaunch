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

# Restore the launcher's complete version catalogue and installed-version discovery.
# This exposes releases, snapshots, legacy beta/alpha and installed custom profiles
# (including compatible Forge/Fabric profiles) instead of hard-coding 1.8.1.
version_adapter = Path("app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/profiles/VersionListAdapter.java")
va = version_adapter.read_text()
va = va.replace('import java.util.ArrayList;\n', '')
va = va.replace('item -> item.type.equals("release") && item.id.equals("1.8.1")',
                'item -> item.type.equals("release")')
va = va.replace('item -> false', 'item -> item.type.equals("snapshot")', 1)
va = va.replace('item -> false', 'item -> item.type.equals("old_beta")', 1)
va = va.replace('item -> false', 'item -> item.type.equals("old_alpha")', 1)
filtered_installed = """        String[] installedVersions = new File(Tools.DIR_GAME_NEW + "/versions").list();
        if (installedVersions == null) {
            mInstalledVersions = null;
        } else {
            List<String> supportedVersions = new ArrayList<>();
            for (String version : installedVersions) {
                if ("1.8.1".equals(version)) supportedVersions.add(version);
            }
            mInstalledVersions = supportedVersions.toArray(new String[0]);
            Arrays.sort(mInstalledVersions);
        }"""
original_installed = """        mInstalledVersions = new File(Tools.DIR_GAME_NEW + "/versions").list();
        if(mInstalledVersions != null)
            Arrays.sort(mInstalledVersions);"""
if filtered_installed not in va:
    raise SystemExit("Could not find the previous 1.8.1 installed-version filter")
va = va.replace(filtered_installed, original_installed)
version_adapter.write_text(va)

# Remove the old 1.8.1-only launch guard. The engine validates each selected profile.
launcher_activity = Path("app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/LauncherActivity.java")
la = launcher_activity.read_text()
guard = """        if (!"1.8.1".equals(prof.lastVersionId)) {
            Toast.makeText(this, "JLaunch Beta supports Minecraft Java 1.8.1 only.", Toast.LENGTH_LONG).show();
            return false;
        }
"""
if guard not in la:
    raise SystemExit("Could not find the previous Minecraft 1.8.1 launch guard")
la = la.replace(guard, "", 1)
launcher_activity.write_text(la)
