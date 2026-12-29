
# |(\_:\_:)

Returns the result of performing a bitwise OR operation on the two given values.
```swift
static func | (lhs: Self, rhs: Self) -> Self
```

## Parameters

An integer value.
Another integer value.
## Discussion

A bitwise OR operation results in a value that has each bit set to `1` where *one or both* of its arguments have that bit set to `1`. For example:
```swift
let x: UInt8 = 5          // 0b00000101
let y: UInt8 = 14         // 0b00001110
let z = x | y             // 0b00001111
// z == 15
```

## Bitwise Operations

- [&(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/&(_:_:))
- [&=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/&=(_:_:))
- [|=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/_=(_:_:)-4vfmj)
- [^(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/_(_:_:)-3qw5d)
- [^=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/_=(_:_:)-1fatv)
- [~(\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/~(_:))