
# Getting started with swiftly

Start using swiftly and Swift.
## Overview

To get started with swiftly you can download it from [swift.org](https://swift.org/download), and extract the package.
Swiftly installs itself and downloads the latest available Swift toolchain. Follow the prompts for any additional steps that may be required. Once everything is done you can begin using swift.
```swift
$ swift --version

Swift version 6.0.3 (swift-6.0.3-RELEASE)
...

$ swift build        # Build with the latest (6.0.3) toolchain
```

You can install (and use) another release toolchain:
```swift
$ swiftly install --use 5.10

$ swift --version

Swift version 5.10.1 (swift-5.10.1-RELEASE)
...

$ swift build    # Build with the 5.10.1 toolchain
```

Quickly test your package with the latest nightly snapshot to prepare for the next release:
```swift
$ swiftly install main-snapshot
$ swiftly run swift test +main-snapshot   # Run "swift test" with the main-snapshot toolchain
$ swift build                             # Continue to build with my usual toolchain
```

Uninstall this toolchain after you’re finished with it:
```swift
$ swiftly uninstall main-snapshot
```

## Installing toolchains through an HTTP proxy

Swiftly downloads a list of toolchains from https://www.swift.org/ and retrieves them from CDN via https://download.swift.org. If your environment requires a proxy, Swiftly attempts to use the standard environment variables `http_proxy`, `HTTP_PROXY`, `https_proxy` or `HTTPS_PROXY` to determine which proxy server to use instead of making a direct connection.
To download latest nightly snapshot using a proxy:
```swift
$ export https_proxy=http://proxy:3128
$ swiftly install main-snapshot
```

## See Also:

- [Add shell auto-completions](https://docs.swift.org/latest/documentation/swiftlydocs/shell-autocompletion)
- [Install Swift toolchains](https://docs.swift.org/latest/documentation/swiftlydocs/install-toolchains)
- [Use Swift toolchains](https://docs.swift.org/latest/documentation/swiftlydocs/use-toolchains)
- [Uninstall Swift toolchains](https://docs.swift.org/latest/documentation/swiftlydocs/uninstall-toolchains)
- [swiftly](https://docs.swift.org/latest/documentation/swiftlydocs/swiftly-cli-reference)