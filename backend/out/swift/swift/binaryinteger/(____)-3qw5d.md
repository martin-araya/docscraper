
# ^(\_:\_:)

Returns the result of performing a bitwise XOR operation on the two given values.
```swift
static func ^ (lhs: Self, rhs: Self) -> Self
```

## Parameters

An integer value.
Another integer value.
## Discussion

A bitwise XOR operation, also known as an exclusive OR operation, results in a value that has each bit set to `1` where *one or the other but not both* of its arguments had that bit set to `1`. For example:
```swift
let x: UInt8 = 5          // 0b00000101
let y: UInt8 = 14         // 0b00001110
let z = x ^ y             // 0b00001011
// z == 11
```

## Bitwise Operations

- [&(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/&(_:_:))
- [&=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/&=(_:_:))
- [|(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/_(_:_:)-6qhsw)
- [|=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/_=(_:_:)-4vfmj)
- [^=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/_=(_:_:)-1fatv)
- [~(\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/~(_:))