
# Linux

Build and host libraries, apps, and services on Linux.
## Overview

Linux is a **Tier 1** platform under [SP-0001, Swift Platform Support Tiers](https://github.com/swiftlang/swift-evolution/blob/main/policies/0001-platform-support-tiers.md), and a toolchain host. The Swift project provides official toolchain builds, so you can both develop and deploy Swift on Linux.
### Platform support

```mermaid
block-beta
columns 2
  h_0["<b>Distribution</b>"]
  h_1["<b>Minimum version</b>"]
  c_0_0["Ubuntu"]
  c_0_1["22.04"]
  c_1_0["Debian"]
  c_1_1["12"]
  c_2_0["Fedora"]
  c_2_1["41"]
  c_3_0["Amazon Linux"]
  c_3_1["2023"]
  c_4_0["Red Hat Universal Base Image"]
  c_4_1["9"]
```

| Distribution | Minimum version |
|---|---|
| Ubuntu | 22.04 |
| Debian | 12 |
| Fedora | 41 |
| Amazon Linux | 2023 |
| Red Hat Universal Base Image | 9 |


Every supported distribution includes the same set of tools: Swift Package Manager, SourceKit-LSP, the LLDB debugger, and the Swift REPL.
Apple Inc. owns support for Linux and requires pull request testing to pass before merging changes that affect it. See [Install Swift on Linux](https://www.swift.org/getting-started/#on-linux) to get started, or the full [platform support matrix](https://www.swift.org/platform-support/) for how Linux compares with every other platform Swift supports.