
# subscript(unchecked:)

Accesses the element at the specified index in the `Span`.
```swift
subscript(unchecked position: Index) -> Element { borrow }
```

## Parameters

The offset of the element to access. `position` must be greater or equal to zero, and less than `count`.
## Overview

This subscript does not validate `position`. Using this subscript with an invalid `position` results in undefined behaviour.
O(1)