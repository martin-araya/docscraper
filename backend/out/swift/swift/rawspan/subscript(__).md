
# subscript(\_:)

Accesses the byte at the specified offset in the span.
```swift
subscript(byteOffset: Int) -> UInt8 { get }
```

## Parameters

The offset of the byte to access. `byteOffset` must be greater than or equal to zero, and less than `byteCount`.