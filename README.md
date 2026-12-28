# JLaunch

JLaunch is an Android launcher project for Minecraft: Java Edition 1.8.1.

## Build

GitHub Actions checks out the Amethyst Android launcher engine, applies JLaunch branding, and builds a debug APK.

Open **Actions → JLaunch Android Debug APK** to monitor builds. Download the `JLaunch-debug-apk` artifact after a successful run.

## First launch

Minecraft Java Edition requires a Microsoft account that owns Minecraft: Java Edition. Sign in with your own account in the launcher. Game files are downloaded from official game services; this project does not bundle proprietary Minecraft assets.

## Engine and license

The launcher engine is based on [Amethyst Android](https://github.com/AngelAuraMC/Amethyst-Android), licensed under LGPL-3.0. See the upstream repository for license notices and source obligations.

## Current milestone

The initial CI milestone builds a branded Android launcher. Automatic first-run selection and launch of Minecraft 1.8.1 still need to be implemented and verified after the first APK build.
