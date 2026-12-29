
# subscript(unchecked:)

Accesses the element at the specified index.
```swift
subscript(unchecked index: Index) -> Element { borrow mutate }
```

## Parameters

A valid index into this span.
## Overview

This subscript does not validate `index`; this is an unsafe operation.
O(1)