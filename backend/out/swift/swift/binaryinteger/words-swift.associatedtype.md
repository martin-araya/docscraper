
# Words

A type that represents the words of a binary integer.
```swift
associatedtype Words : RandomAccessCollection where Self.Words.Element == UInt, Self.Words.Index == Int
```

## Discussion

The `Words` type must conform to the `RandomAccessCollection` protocol with an `Element` type of `UInt` and `Index` type of `Int`.
## Working with Binary Representation

- [bitWidth](https://docs.swift.org/latest/documentation/swift/binaryinteger/bitwidth)
- [trailingZeroBitCount](https://docs.swift.org/latest/documentation/swift/binaryinteger/trailingzerobitcount)
- [words](https://docs.swift.org/latest/documentation/swift/binaryinteger/words-swift.property)