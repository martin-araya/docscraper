
# Tab

A container directive that holds general markup content describing an individual tab within a tab-based layout.
```swift
@Tab(_ title: String) {
    ...
}
```

## Parameters

The title that should identify the content in this tab when rendered. **(required)**
## Overview

To add a new tab to a [TabNavigator](https://docs.swift.org/latest/documentation/docc/tabnavigator), add a `@Tab` directive within the content of the `@TabNavigator` directive.