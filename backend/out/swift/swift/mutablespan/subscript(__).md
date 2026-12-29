
# subscript(\_:)

Accesses the element at the specified index in the `MutableSpan`.
```swift
subscript(position: Index) -> Element { borrow mutate }
```

## Parameters

The offset of the element to access. `position` must be greater or equal to zero, and less than `count`.
## Overview

O(1)