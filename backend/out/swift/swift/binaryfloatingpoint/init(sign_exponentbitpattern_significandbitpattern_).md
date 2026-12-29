
# init(sign:exponentBitPattern:significandBitPattern:)

Creates a new instance from the specified sign and bit patterns.
```swift
init(sign: FloatingPointSign, exponentBitPattern: RawExponent, significandBitPattern: RawSignificand)
```

## Parameters

The sign of the new value.
The bit pattern to use for the exponent field of the new value.
The bit pattern to use for the significand field of the new value.
## Discussion

The values passed as `exponentBitPattern` and `significandBitPattern` are interpreted in the binary interchange format defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).
## Working with Binary Representation

- [binade](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/binade)
- [exponentBitPattern](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/exponentbitpattern)
- [significandBitPattern](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/significandbitpattern)
- [significandWidth](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/significandwidth)
- [exponentBitCount](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/exponentbitcount)
- [significandBitCount](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/significandbitcount)
- [RawExponent](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/rawexponent)
- [RawSignificand](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/rawsignificand)