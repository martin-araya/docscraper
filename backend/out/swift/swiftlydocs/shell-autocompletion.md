
# Add shell auto-completions

Generate shell autocompletions for swiftly.
## Overview

Swiftly can generate shell autocompletion scripts for your shell to automatically complete subcommands, arguments, options and flags. It does this using the [swift-argument-parser](https://apple.github.io/swift-argument-parser/documentation/argumentparser/installingcompletionscripts/), which has support for Bash, Z shell, and Fish.
You can ask swiftly to generate the script using the hidden `--generate-completion-script` flag with the type of shell like this:
```swift
swiftly --generate-completion-script <shell>
```

Once you have installed the completions you can type out a swiftly command, and press a special key (for example, tab) and the shell will show you the available subcommand, argument, or options to make it easier to assemble a working command-line.
## Guides

- [Install Swift toolchains](https://docs.swift.org/latest/documentation/swiftlydocs/install-toolchains)
- [Use Swift toolchains](https://docs.swift.org/latest/documentation/swiftlydocs/use-toolchains)
- [Uninstall Swift toolchains](https://docs.swift.org/latest/documentation/swiftlydocs/uninstall-toolchains)
- [Update Swift toolchains](https://docs.swift.org/latest/documentation/swiftlydocs/update-toolchain)
- [Install swiftly automatically](https://docs.swift.org/latest/documentation/swiftlydocs/automated-install)
- [Troubleshooting](https://docs.swift.org/latest/documentation/swiftlydocs/trouble)