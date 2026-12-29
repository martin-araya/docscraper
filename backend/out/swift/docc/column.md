
# Column

A container directive that holds general markup content describing a column with a row in a grid-based layout.
```swift
@Column(size: Int = 1) {
    ...
}
```

## Parameters

The size of this column. **(optional)**
Specify a value greater than `1` to make this column span multiple columns in the parent [Row](https://docs.swift.org/latest/documentation/docc/row).
## Overview

Create a column inside a [Row](https://docs.swift.org/latest/documentation/docc/row) by nesting a `@Column` directive within the content for an `@Row` directive.