
# unicodeScalar

A single Unicode scalar value.
```swift
var unicodeScalar: Unicode.Scalar { get }
```

## Discussion

Accessing this property when `hasPointerRepresentation` is `true` triggers a runtime error.