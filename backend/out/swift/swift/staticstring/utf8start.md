
# utf8Start

A pointer to a null-terminated sequence of UTF-8 code units.
```swift
var utf8Start: UnsafePointer<UInt8> { get }
```

## Discussion

Accessing this property when `hasPointerRepresentation` is `false` triggers a runtime error.