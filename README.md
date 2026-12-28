# JLaunch

JLaunch is an Android launcher for Minecraft: Java Edition, with support for multiple game versions.

## JLaunch 1.2 Beta

Open [GitHub Releases](https://github.com/andr34s2018-commits/JLaunch/releases) for beta builds and APK assets.

## Version support

- Official releases and snapshots from the Minecraft version catalogue
- Legacy beta and alpha entries exposed by the upstream version catalogue
- Installed custom version profiles, including compatible Forge and Fabric profiles
- Existing upstream mod-loader and modpack installation flows

Import compatibility depends on the package type and its required version metadata, libraries, assets, and loader files. Arbitrary archives or standalone JAR files are not guaranteed to be importable or launchable automatically.

## Build

GitHub Actions checks out the Amethyst Android launcher engine, applies JLaunch branding and configuration, then builds a debug APK.

Open [GitHub Actions](https://github.com/andr34s2018-commits/JLaunch/actions) to view build history.

## Branding and controls

- App name: JLaunch
- Package ID: com.jlaunch.android
- Landscape orientation
- Offline/local account creation
- Native touch controls and gamepad support from the launcher engine

## Engine and license

The launcher engine is based on [Amethyst Android](https://github.com/AngelAuraMC/Amethyst-Android), licensed under LGPL-3.0. See the upstream repository for license notices and source obligations.
