
# trailingZeroBitCount

The number of trailing zeros in this value’s binary representation.
```swift
var trailingZeroBitCount: Int { get }
```

## Discussion

For example, in a fixed-width integer type with a `bitWidth` value of 8, the number -8 has three trailing zeros.
```swift
let x = Int8(bitPattern: 0b1111_1000)
// x == -8
// x.trailingZeroBitCount == 3
```

If the value is zero, then `trailingZeroBitCount` is equal to `bitWidth`.
## Working with Binary Representation

- [bitWidth](https://docs.swift.org/latest/documentation/swift/binaryinteger/bitwidth)
- [words](https://docs.swift.org/latest/documentation/swift/binaryinteger/words-swift.property)
- [Words](https://docs.swift.org/latest/documentation/swift/binaryinteger/words-swift.associatedtype)