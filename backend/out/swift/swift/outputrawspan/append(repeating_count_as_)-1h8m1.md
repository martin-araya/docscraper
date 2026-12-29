
# append(repeating:count:as:)

Appends the given value’s bytes repeatedly to this span’s bytes.
```swift
@lifetime(self: copy self) mutating func append<T>(repeating repeatedValue: T, count: Int, as type: T.Type) where T : BitwiseCopyable
```

## Parameters

The value to store as raw bytes.
The number of copies of `repeatedValue` to append to this span.
The type of the instance to store repeatedly.