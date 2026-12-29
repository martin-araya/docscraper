
# storeBytes(repeating:count:as:)

Stores the given value’s bytes repeatedly into this span’s memory.
```swift
@_lifetime(self: copy self) mutating func storeBytes<T>(repeating repeatedValue: T, count: Int, as type: T.Type) where T : BitwiseCopyable, T : ConvertibleToBytes
```

## Parameters

The value to store as raw bytes.
The number of copies of `repeatedValue` to store into this span.
The type of the instance to store repeatedly.
## Discussion

There must be at least `` count * MemoryLayout<T>.stride `` bytes available in the span.