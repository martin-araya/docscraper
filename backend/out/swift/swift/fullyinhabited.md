
# FullyInhabited

A protocol for types whose memory can safely be written as or read from raw bytes.
```swift
typealias FullyInhabited = ConvertibleToBytes & ConvertibleFromBytes
```

## Safe Access to Raw Bytes

- [ConvertibleFromBytes](https://docs.swift.org/latest/documentation/swift/convertiblefrombytes)
- [ConvertibleToBytes](https://docs.swift.org/latest/documentation/swift/convertibletobytes)
- [ByteOrder](https://docs.swift.org/latest/documentation/swift/byteorder)
- [bitCast(\_:to:)](https://docs.swift.org/latest/documentation/swift/bitcast(_:to:))