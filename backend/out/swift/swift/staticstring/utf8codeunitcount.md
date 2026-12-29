
# utf8CodeUnitCount

The number of UTF-8 code units (excluding the null terminator).
```swift
var utf8CodeUnitCount: Int { get }
```

## Discussion

Accessing this property when `hasPointerRepresentation` is `false` triggers a runtime error.