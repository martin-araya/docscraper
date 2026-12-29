
# init(bitPattern:)

Creates a new value with the given bit pattern.
```swift
init(bitPattern: UInt32)
```

## Parameters

The integer encoding of a `Float` instance.
## Discussion

The value passed as `bitPattern` is interpreted in the binary interchange format defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).
## Working with Binary Representation

- [bitPattern](https://docs.swift.org/latest/documentation/swift/float/bitpattern)
- [significandBitPattern](https://docs.swift.org/latest/documentation/swift/float/significandbitpattern)
- [significandWidth](https://docs.swift.org/latest/documentation/swift/float/significandwidth)
- [exponentBitPattern](https://docs.swift.org/latest/documentation/swift/float/exponentbitpattern)
- [significandBitCount](https://docs.swift.org/latest/documentation/swift/float/significandbitcount)
- [exponentBitCount](https://docs.swift.org/latest/documentation/swift/float/exponentbitcount)
- [radix](https://docs.swift.org/latest/documentation/swift/float/radix)
- [init(sign:exponentBitPattern:significandBitPattern:)](https://docs.swift.org/latest/documentation/swift/float/init(sign:exponentbitpattern:significandbitpattern:))
- [init(nan:signaling:)](https://docs.swift.org/latest/documentation/swift/float/init(nan:signaling:))
- [Float.Exponent](https://docs.swift.org/latest/documentation/swift/float/exponent-swift.typealias)
- [Float.RawSignificand](https://docs.swift.org/latest/documentation/swift/float/rawsignificand)