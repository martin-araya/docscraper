
# significandBitPattern

The raw encoding of the value’s significand field.
```swift
var significandBitPattern: RawSignificand { get }
```

## Discussion

The `significandBitPattern` property does not include the leading integral bit of the significand, even for types like `Float80` that store it explicitly.
## Working with Binary Representation

- [binade](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/binade)
- [exponentBitPattern](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/exponentbitpattern)
- [significandWidth](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/significandwidth)
- [exponentBitCount](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/exponentbitcount)
- [significandBitCount](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/significandbitcount)
- [init(sign:exponentBitPattern:significandBitPattern:)](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/init(sign:exponentbitpattern:significandbitpattern:))
- [RawExponent](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/rawexponent)
- [RawSignificand](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/rawsignificand)