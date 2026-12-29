
# subscript(\_:)

Accesses the element at the specified position.
```swift
subscript(position: Int) -> Element { borrow mutate }
```

## Parameters

The position of the element to access. The position must be a valid index of the array that is not equal to the `endIndex` property.
## Overview

O(1)