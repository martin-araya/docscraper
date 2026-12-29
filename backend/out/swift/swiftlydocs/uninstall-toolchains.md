
# Uninstall Swift toolchains

Remove unneeded Swift toolchains.
## Overview

After installing several toolchains the list of the available toolchains may become unwieldy, and each toolchain can occupy substantial storage space. This guide covers how to uninstall no longer needed toolchains that were installed with swiftly.
If you have a released version that you want to uninstall then give the exact three digit version (major, minor and patch):
```swift
$ swiftly uninstall 5.6.1
```

When you’re done working with every patch of a minor Swift release you can remove them all by omitting the patch version.
```swift
$ swiftly uninstall 5.6
```

Snapshots can be removed individually using the version (or main) and the date.
```swift
$ swiftly uninstall main-snapshot-2022-08-30
$ swiftly uninstall 5.7-snapshot-2022-08-30
```

It can be time consuming to remove all of the snapshots that you have installed. You can remove all of the main or version snapshots with one command.
```swift
$ swiftly uninstall main-snapshot
$ swiftly uninstall 5.7-snapshot
```

You can see the installed toolchains that remain with the list subcommand:
```swift
$ swiftly list

Installed release toolchains
----------------------------
Swift 5.10.1 (in use)

Installed snapshot toolchains
-----------------------------
```

Here you have seen how you can uninstall toolchains in different ways using swiftly to help manage your development environment.
## Guides

- [Install Swift toolchains](https://docs.swift.org/latest/documentation/swiftlydocs/install-toolchains)
- [Use Swift toolchains](https://docs.swift.org/latest/documentation/swiftlydocs/use-toolchains)
- [Add shell auto-completions](https://docs.swift.org/latest/documentation/swiftlydocs/shell-autocompletion)
- [Update Swift toolchains](https://docs.swift.org/latest/documentation/swiftlydocs/update-toolchain)
- [Install swiftly automatically](https://docs.swift.org/latest/documentation/swiftlydocs/automated-install)
- [Troubleshooting](https://docs.swift.org/latest/documentation/swiftlydocs/trouble)