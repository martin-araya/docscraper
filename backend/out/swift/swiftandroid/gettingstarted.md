
# Getting Started

Install the Swift toolchain, Android NDK, and Swift SDK for Android
## Overview

Development requires three components:
1. **Swift Toolchain** – install with [swiftly](https://github.com/swiftlang/swiftly): `` swiftly install latest ``
2. **Android NDK** – download from [developer.android.com](https://developer.android.com/ndk/downloads) (r27d+ recommended)
3. **Swift SDK for Android** – install with `` swift sdk install `` (see [swift.org](https://www.swift.org/documentation/articles/swift-sdk-for-android-getting-started.html))

## Hello World

```shell
$ swift package init --type executable
$ swift build --swift-sdk aarch64-unknown-linux-android28
$ adb push .build/aarch64-unknown-linux-android28/debug/HelloWorld /data/local/tmp/
$ adb shell /data/local/tmp/HelloWorld
Hello, world!
```

## Target triples

```mermaid
block-beta
columns 2
  h_0["<b>Architecture</b>"]
  h_1["<b>Triple</b>"]
  c_0_0["ARM64"]
  c_0_1["`aarch64-unknown-linux-android28`"]
  c_1_0["ARM32"]
  c_1_1["`armv7-unknown-linux-androideabi28`"]
  c_2_0["x86\_64"]
  c_2_1["`x86_64-unknown-linux-android28`"]
```

| Architecture | Triple |
|---|---|
| ARM64 | `aarch64-unknown-linux-android28` |
| ARM32 | `armv7-unknown-linux-androideabi28` |
| x86\_64 | `x86_64-unknown-linux-android28` |


## Getting Started

- [Building for Android](https://docs.swift.org/latest/documentation/swiftandroid/buildingforandroid)