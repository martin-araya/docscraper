
# subscript(\_:)

Accesses the element at the specified position.
```swift
subscript(position: Index) -> Element { get }
```

## Parameters

The position of the element to access. `position` must be a valid index of the collection that is not equal to the `endIndex` property.
## Return Value

The key-value pair at position `position`.