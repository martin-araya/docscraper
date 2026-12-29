
# AutomaticArticleSubheading

A directive that modifies Swift-DocC’s default behavior for automatic subheading generation on article pages.
```swift
@AutomaticArticleSubheading(_ enabledness: Enabledness)
```

## Parameters

Whether or not DocC generates automatic second-level “Overview” subheadings. **(required)**
`enabled`
`disabled`
## Overview

By default, articles receive a second-level “Overview” heading unless the author explicitly writes some other H2 heading below the abstract. This allows for opting out of that behavior.
## Adjusting Automatic Behaviors

- [AutomaticSeeAlso](https://docs.swift.org/latest/documentation/docc/automaticseealso)
- [AutomaticTitleHeading](https://docs.swift.org/latest/documentation/docc/automatictitleheading)