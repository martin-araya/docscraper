
# init(\_:)

Creates a new raw pointer from the given mutable raw pointer.
```swift
init?(_ other: UnsafeMutableRawPointer?)
```

## Parameters

The mutable raw pointer to convert. If `other` is `nil`, the result is `nil`.
## Discussion

Use this initializer to explicitly convert `other` to an `UnsafeRawPointer` instance. This initializer creates a new pointer to the same address as `other` and performs no allocation or copying.