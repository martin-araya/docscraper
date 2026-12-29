
# init(bitPattern:)

Creates a new value with the given bit pattern.
```swift
init(bitPattern: UInt64)
```

## Parameters

The integer encoding of a `Double` instance.
## Discussion

The value passed as `bitPattern` is interpreted in the binary interchange format defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).
## Working with Binary Representation

- [bitPattern](https://docs.swift.org/latest/documentation/swift/double/bitpattern)
- [significandBitPattern](https://docs.swift.org/latest/documentation/swift/double/significandbitpattern)
- [significandWidth](https://docs.swift.org/latest/documentation/swift/double/significandwidth)
- [exponentBitPattern](https://docs.swift.org/latest/documentation/swift/double/exponentbitpattern)
- [significandBitCount](https://docs.swift.org/latest/documentation/swift/double/significandbitcount)
- [exponentBitCount](https://docs.swift.org/latest/documentation/swift/double/exponentbitcount)
- [radix](https://docs.swift.org/latest/documentation/swift/double/radix)
- [init(sign:exponentBitPattern:significandBitPattern:)](https://docs.swift.org/latest/documentation/swift/double/init(sign:exponentbitpattern:significandbitpattern:))
- [init(nan:signaling:)](https://docs.swift.org/latest/documentation/swift/double/init(nan:signaling:))
- [Double.Exponent](https://docs.swift.org/latest/documentation/swift/double/exponent-swift.typealias)
- [Double.RawSignificand](https://docs.swift.org/latest/documentation/swift/double/rawsignificand)