
# subscript(unchecked:)

Accesses the element at the specified position.
```swift
subscript(unchecked i: Index) -> Element { get set }
```

## Parameters

The position of the element to access. `i` must be a valid index of the array that is not equal to the `endIndex` property.
## Overview

This subscript trades safety for performance. Using an invalid index results in undefined behavior.
O(1)