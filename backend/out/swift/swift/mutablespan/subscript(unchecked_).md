
# subscript(unchecked:)

Accesses the element at the specified index in the `MutableSpan`.
```swift
subscript(unchecked position: Index) -> Element { borrow mutate }
```

## Parameters

The offset of the element to access. `position` must be greater or equal to zero, and less than `count`.
## Overview

This subscript does not validate `position`; this is an unsafe operation.
O(1)