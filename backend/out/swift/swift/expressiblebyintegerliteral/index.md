
# ExpressibleByIntegerLiteral

A type that can be initialized with an integer literal.
```swift
protocol ExpressibleByIntegerLiteral
```

## Overview

The standard library integer and floating-point types, such as `Int` and `Double`, conform to the `ExpressibleByIntegerLiteral` protocol. You can initialize a variable or constant of any of these types by assigning an integer literal.
```swift
// Type inferred as 'Int'
let cookieCount = 12

// An array of 'Int'
let chipsPerCookie = [21, 22, 25, 23, 24, 19]

// A floating-point value initialized using an integer literal
let redPercentage: Double = 1
// redPercentage == 1.0
```

## Conforming to ExpressibleByIntegerLiteral

To add `ExpressibleByIntegerLiteral` conformance to your custom type, implement the required initializer.
## Inherited By

[BinaryFloatingPoint](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint) · [BinaryInteger](https://docs.swift.org/latest/documentation/swift/binaryinteger) · [FixedWidthInteger](https://docs.swift.org/latest/documentation/swift/fixedwidthinteger) · [FloatingPoint](https://docs.swift.org/latest/documentation/swift/floatingpoint) · [Numeric](https://docs.swift.org/latest/documentation/swift/numeric) · [SignedInteger](https://docs.swift.org/latest/documentation/swift/signedinteger) · [SignedNumeric](https://docs.swift.org/latest/documentation/swift/signednumeric) · [UnsignedInteger](https://docs.swift.org/latest/documentation/swift/unsignedinteger)
## Conforming Types

[Backtrace.Address](https://docs.swift.org/latest/documentation/runtime/backtrace/address) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int128](https://docs.swift.org/latest/documentation/swift/int128) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8) · [StaticBigInt](https://docs.swift.org/latest/documentation/swift/staticbigint) · [UInt](https://docs.swift.org/latest/documentation/swift/uint) · [UInt128](https://docs.swift.org/latest/documentation/swift/uint128) · [UInt16](https://docs.swift.org/latest/documentation/swift/uint16) · [UInt32](https://docs.swift.org/latest/documentation/swift/uint32) · [UInt64](https://docs.swift.org/latest/documentation/swift/uint64) · [UInt8](https://docs.swift.org/latest/documentation/swift/uint8)
## Value Literals

- [ExpressibleByFloatLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyfloatliteral)
- [ExpressibleByBooleanLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebybooleanliteral)
- [ExpressibleByNilLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebynilliteral)
- [StaticBigInt](https://docs.swift.org/latest/documentation/swift/staticbigint)