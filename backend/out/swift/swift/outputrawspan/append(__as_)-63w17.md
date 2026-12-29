
# append(\_:as:)

Appends the given value’s bytes to this span’s bytes.
```swift
@lifetime(self: copy self) mutating func append<T>(_ value: T, as type: T.Type) where T : BitwiseCopyable
```

## Parameters

The value to store as raw bytes.
The type of the value.