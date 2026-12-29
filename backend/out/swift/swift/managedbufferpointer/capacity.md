
# capacity

The actual number of elements that can be stored in this object.
```swift
var capacity: Int { get }
```

## Discussion

This value may be nontrivial to compute; it is usually a good idea to store this information in the “header” area when an instance is created.
## Inspecting a Buffer

- [header](https://docs.swift.org/latest/documentation/swift/managedbufferpointer/header)
- [buffer](https://docs.swift.org/latest/documentation/swift/managedbufferpointer/buffer)
- [isUniqueReference()](https://docs.swift.org/latest/documentation/swift/managedbufferpointer/isuniquereference())