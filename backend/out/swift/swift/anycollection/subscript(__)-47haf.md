
# subscript(\_:)

Accesses a view of this collection with the elements at the given indices.
```swift
subscript(subranges: RangeSet<Index>) -> DiscontiguousSlice<Self> { get }
```

## Parameters

The indices of the elements to retrieve from this collection.
## Return Value

A collection of the elements at the positions in `subranges`.
## Overview

O(1)