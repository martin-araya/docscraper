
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
let x = Double(nan: 0, signaling: false)
print(x == .nan)
// Prints "false"
print(x.isNaN)
// Prints "true"
```

## Working with Binary Representation

- [bitPattern](https://docs.swift.org/latest/documentation/swift/double/bitpattern)
- [significandBitPattern](https://docs.swift.org/latest/documentation/swift/double/significandbitpattern)
- [significandWidth](https://docs.swift.org/latest/documentation/swift/double/significandwidth)
- [exponentBitPattern](https://docs.swift.org/latest/documentation/swift/double/exponentbitpattern)
- [significandBitCount](https://docs.swift.org/latest/documentation/swift/double/significandbitcount)
- [exponentBitCount](https://docs.swift.org/latest/documentation/swift/double/exponentbitcount)
- [radix](https://docs.swift.org/latest/documentation/swift/double/radix)
- [init(bitPattern:)](https://docs.swift.org/latest/documentation/swift/double/init(bitpattern:))
- [init(sign:exponentBitPattern:significandBitPattern:)](https://docs.swift.org/latest/documentation/swift/double/init(sign:exponentbitpattern:significandbitpattern:))
- [Double.Exponent](https://docs.swift.org/latest/documentation/swift/double/exponent-swift.typealias)
- [Double.RawSignificand](https://docs.swift.org/latest/documentation/swift/double/rawsignificand)