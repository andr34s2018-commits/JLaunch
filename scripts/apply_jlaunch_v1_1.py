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
g, count = re.subn(r'versionName\s+getVersionName\(\)', 'versionName "1.1-beta"', g, count=1)
if count != 1:
    raise SystemExit("Could not safely set app versionName to 1.1-beta")
gradle.write_text(g)

# Enable local/offline account creation without requiring an existing Microsoft account.
local_login = Path("app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/fragments/LocalLoginFragment.java")
ll = local_login.read_text()
ll = ll.replace("import static net.kdt.pojavlaunch.Tools.hasOnlineProfile;\\n\\n", "")
ll = ll.replace('''        // This is overkill but meh
        if (!hasOnlineProfile()){
            Tools.swapFragment(requireActivity(), MainMenuFragment.class, MainMenuFragment.TAG, null);
        }
''', "")
local_login.write_text(ll)

auth_select = Path("app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/fragments/SelectAuthFragment.java")
auth = auth_select.read_text()
auth = auth.replace("import static net.kdt.pojavlaunch.Tools.hasNoOnlineProfileDialog;\\n\\n", "")
auth = auth.replace('mLocalButton.setOnClickListener(v -> hasNoOnlineProfileDialog(requireActivity(), () -> Tools.swapFragment(requireActivity(), LocalLoginFragment.class, LocalLoginFragment.TAG, null)));',
                    'mLocalButton.setOnClickListener(v -> Tools.swapFragment(requireActivity(), LocalLoginFragment.class, LocalLoginFragment.TAG, null));')
auth_select.write_text(auth)

# Restrict the version picker and launch validation to Minecraft Java 1.8.1.
version_adapter = Path("app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/profiles/VersionListAdapter.java")
va = version_adapter.read_text()
va = va.replace('import java.util.Arrays;\n', 'import java.util.ArrayList;\nimport java.util.Arrays;\n')
va = va.replace('item -> item.type.equals("release")', 'item -> item.type.equals("release") && item.id.equals("1.8.1")')
va = va.replace('item -> item.type.equals("snapshot")', 'item -> false')
va = va.replace('item -> item.type.equals("old_beta")', 'item -> false')
va = va.replace('item -> item.type.equals("old_alpha")', 'item -> false')
old_installed = '''        mInstalledVersions = new File(Tools.DIR_GAME_NEW + "/versions").list();
        if(mInstalledVersions != null)
            Arrays.sort(mInstalledVersions);'''
new_installed = '''        String[] installedVersions = new File(Tools.DIR_GAME_NEW + "/versions").list();
        if (installedVersions == null) {
            mInstalledVersions = null;
        } else {
            List<String> supportedVersions = new ArrayList<>();
            for (String version : installedVersions) {
                if ("1.8.1".equals(version)) supportedVersions.add(version);
            }
            mInstalledVersions = supportedVersions.toArray(new String[0]);
            Arrays.sort(mInstalledVersions);
        }'''
if old_installed not in va:
    raise SystemExit("Could not safely filter installed versions")
va = va.replace(old_installed, new_installed)
version_adapter.write_text(va)

launcher_activity = Path("app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/LauncherActivity.java")
la = launcher_activity.read_text()
needle = '''        if (prof == null || prof.lastVersionId == null || "Unknown".equals(prof.lastVersionId)){
            Toast.makeText(this, R.string.error_no_version, Toast.LENGTH_LONG).show();
            return false;
        }
'''
replacement = needle + '''        if (!"1.8.1".equals(prof.lastVersionId)) {
            Toast.makeText(this, "JLaunch Beta supports Minecraft Java 1.8.1 only.", Toast.LENGTH_LONG).show();
            return false;
        }
'''
if needle not in la:
    raise SystemExit("Could not safely add Minecraft 1.8.1 launch guard")
la = la.replace(needle, replacement, 1)
launcher_activity.write_text(la)
