
# subscript(\_:)

Accesses the element at the specified position.
```swift
subscript(i: Index) -> Element { get set }
```

## Parameters

The position of the element to access. `i` must be a valid index of the array that is not equal to the `endIndex` property.
## Overview

O(1)