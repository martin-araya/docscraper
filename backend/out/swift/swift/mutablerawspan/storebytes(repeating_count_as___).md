
# storeBytes(repeating:count:as:\_:)

Stores the given value’s bytes repeatedly into this span’s memory.
```swift
@_lifetime(self: copy self) mutating func storeBytes<T>(repeating repeatedValue: T, count: Int, as type: T.Type, _ byteOrder: ByteOrder) where T : BitwiseCopyable, T : ConvertibleToBytes, T : FixedWidthInteger
```

## Parameters

The value to store as raw bytes.
The number of copies of `repeatedValue` to store into this span.
The type of the instance to store repeatedly.
The order in which the bytes will be encoded to the span.
## Discussion

There must be at least `` count * MemoryLayout<T>.stride `` bytes available in the span.