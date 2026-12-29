
# subscript(\_:)

Accesses the code unit at the specified position.
```swift
subscript(position: Int) -> UTF16.CodeUnit { get }
```

## Parameters

The position of the element to access. `position` must be a valid index of the collection that is not equal to the `endIndex` property.