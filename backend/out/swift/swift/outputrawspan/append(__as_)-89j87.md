
# append(\_:as:)

Appends the given value’s bytes to this span’s bytes.
```swift
@_lifetime(self: copy self) mutating func append<T>(_ value: T, as type: T.Type) where T : BitwiseCopyable, T : ConvertibleToBytes
```

## Parameters

The value to store as raw bytes.
The type of the instance to store.
## Discussion

There must be at least `MemoryLayout<T>.size` bytes available in the span.