
# LosslessStringConvertible

A type that can be represented as a string in a lossless, unambiguous way.
```swift
protocol LosslessStringConvertible : CustomStringConvertible
```

## Overview

For example, the integer value 1050 can be represented in its entirety as the string “1050”.
The description property of a conforming type must be a value-preserving representation of the original value. As such, it should be possible to re-create an instance from its string representation.
## Inherits From

[CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible)
## Inherited By

[FixedWidthInteger](https://docs.swift.org/latest/documentation/swift/fixedwidthinteger) · [StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol)
## Conforming Types

[Backtrace.Address](https://docs.swift.org/latest/documentation/runtime/backtrace/address) · [Bool](https://docs.swift.org/latest/documentation/swift/bool) · [Character](https://docs.swift.org/latest/documentation/swift/character) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int128](https://docs.swift.org/latest/documentation/swift/int128) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8) · [String](https://docs.swift.org/latest/documentation/swift/string) · [Substring](https://docs.swift.org/latest/documentation/swift/substring) · [UInt](https://docs.swift.org/latest/documentation/swift/uint) · [UInt128](https://docs.swift.org/latest/documentation/swift/uint128) · [UInt16](https://docs.swift.org/latest/documentation/swift/uint16) · [UInt32](https://docs.swift.org/latest/documentation/swift/uint32) · [UInt64](https://docs.swift.org/latest/documentation/swift/uint64) · [UInt8](https://docs.swift.org/latest/documentation/swift/uint8) · [Unicode.Scalar](https://docs.swift.org/latest/documentation/swift/unicode/scalar)
## String Representation

- [CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible)
- [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible)