
# SupportedLanguage

A directive that controls what programming languages an article is available in.
```swift
@SupportedLanguage(_ language: SourceLanguage)
```

## Parameters

A source language that this symbol is available in. **(required)**
For supported values, see [SupportedLanguage](https://docs.swift.org/latest/documentation/docc/supportedlanguage).
## Overview

By default, an article is available in the languages the module that’s being documented is available in. Use this directive to override this behavior in a [Metadata](https://docs.swift.org/latest/documentation/docc/metadata) directive:
```markdown
@Metadata {
    @SupportedLanguage(swift)
    @SupportedLanguage(objc)
}
```

This directive supports any language identifier, but only the following are currently supported by Swift-DocC Render:
```mermaid
block-beta
columns 2
  h_0["<b>Identifier</b>"]
  h_1["<b>Language</b>"]
  c_0_0["`swift`"]
  c_0_1["Swift"]
  c_1_0["`objc`, `objective-c`"]
  c_1_1["Objective-C"]
```

| Identifier | Language |
|---|---|
| `swift` | Swift |
| `objc`, `objective-c` | Objective-C |


## Customizing the Languages of an Article

- [AlternateRepresentation](https://docs.swift.org/latest/documentation/docc/alternaterepresentation)