
# subscript(\_:)

Accesses the element at specified position.
```swift
subscript(position: Index) -> Element { get }
```

## Parameters

The position of the element to access. `position` must be a valid index of the range, and must not equal the range’s end index.
## Overview

You can subscript a collection with any valid index other than the collection’s end index. The end index refers to the position one past the last element of a collection, so it doesn’t correspond with an element.