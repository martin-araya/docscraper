
# bitPattern

The bit pattern of the value’s encoding.
```swift
var bitPattern: UInt32 { get }
```

## Discussion

The bit pattern matches the binary interchange format defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).
## Working with Binary Representation

- [significandBitPattern](https://docs.swift.org/latest/documentation/swift/float/significandbitpattern)
- [significandWidth](https://docs.swift.org/latest/documentation/swift/float/significandwidth)
- [exponentBitPattern](https://docs.swift.org/latest/documentation/swift/float/exponentbitpattern)
- [significandBitCount](https://docs.swift.org/latest/documentation/swift/float/significandbitcount)
- [exponentBitCount](https://docs.swift.org/latest/documentation/swift/float/exponentbitcount)
- [radix](https://docs.swift.org/latest/documentation/swift/float/radix)
- [init(bitPattern:)](https://docs.swift.org/latest/documentation/swift/float/init(bitpattern:))
- [init(sign:exponentBitPattern:significandBitPattern:)](https://docs.swift.org/latest/documentation/swift/float/init(sign:exponentbitpattern:significandbitpattern:))
- [init(nan:signaling:)](https://docs.swift.org/latest/documentation/swift/float/init(nan:signaling:))
- [Float.Exponent](https://docs.swift.org/latest/documentation/swift/float/exponent-swift.typealias)
- [Float.RawSignificand](https://docs.swift.org/latest/documentation/swift/float/rawsignificand)