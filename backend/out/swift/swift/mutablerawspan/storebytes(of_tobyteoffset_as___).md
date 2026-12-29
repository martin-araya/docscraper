
# storeBytes(of:toByteOffset:as:\_:)

Stores the given value’s bytes to the specified offset into the span’s memory.
```swift
@_lifetime(self: copy self) mutating func storeBytes<T>(of value: T, toByteOffset offset: Int, as type: T.Type, _ byteOrder: ByteOrder) where T : BitwiseCopyable, T : ConvertibleToBytes, T : FixedWidthInteger
```

## Parameters

The value to store as raw bytes.
The offset in bytes into the span’s memory at which to begin writing the bytes from the value.
The type of the instance to store.
The order in which the bytes will be encoded to the span.
## Discussion

The range of bytes required to store a value of type `T` starting at byte offset `offset` must be completely within the span. `offset` is not required to be aligned for `T`.