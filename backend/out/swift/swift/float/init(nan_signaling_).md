
# init(nan:signaling:)

Creates a NaN (“not a number”) value with the specified payload.
```swift
init(nan payload: RawSignificand, signaling: Bool)
```

## Parameters

The payload to use for the new NaN value.
Pass `true` to create a signaling NaN or `false` to create a quiet NaN.
## Discussion

NaN values compare not equal to every value, including themselves. Most operations with a NaN operand produce a NaN result. Don’t use the equal-to operator (`==`) to test whether a value is NaN. Instead, use the value’s `isNaN` property.
```swift
let x = Float(nan: 0, signaling: false)
print(x == .nan)
// Prints "false"
print(x.isNaN)
// Prints "true"
```

## Working with Binary Representation

- [bitPattern](https://docs.swift.org/latest/documentation/swift/float/bitpattern)
- [significandBitPattern](https://docs.swift.org/latest/documentation/swift/float/significandbitpattern)
- [significandWidth](https://docs.swift.org/latest/documentation/swift/float/significandwidth)
- [exponentBitPattern](https://docs.swift.org/latest/documentation/swift/float/exponentbitpattern)
- [significandBitCount](https://docs.swift.org/latest/documentation/swift/float/significandbitcount)
- [exponentBitCount](https://docs.swift.org/latest/documentation/swift/float/exponentbitcount)
- [radix](https://docs.swift.org/latest/documentation/swift/float/radix)
- [init(bitPattern:)](https://docs.swift.org/latest/documentation/swift/float/init(bitpattern:))
- [init(sign:exponentBitPattern:significandBitPattern:)](https://docs.swift.org/latest/documentation/swift/float/init(sign:exponentbitpattern:significandbitpattern:))
- [Float.Exponent](https://docs.swift.org/latest/documentation/swift/float/exponent-swift.typealias)
- [Float.RawSignificand](https://docs.swift.org/latest/documentation/swift/float/rawsignificand)