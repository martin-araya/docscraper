
# words

A collection containing the words of this value’s binary representation, in order from the least significant to most significant.
```swift
var words: Words { get }
```

## Discussion

Negative values are returned in two’s complement representation, regardless of the type’s underlying implementation.
## Working with Binary Representation

- [bitWidth](https://docs.swift.org/latest/documentation/swift/binaryinteger/bitwidth)
- [trailingZeroBitCount](https://docs.swift.org/latest/documentation/swift/binaryinteger/trailingzerobitcount)
- [Words](https://docs.swift.org/latest/documentation/swift/binaryinteger/words-swift.associatedtype)