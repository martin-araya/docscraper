
# Numeric

A type with values that support multiplication.
```swift
protocol Numeric : AdditiveArithmetic, ExpressibleByIntegerLiteral
```

## Overview

The `Numeric` protocol provides a suitable basis for arithmetic on scalar values, such as integers and floating-point numbers. You can write generic methods that operate on any numeric type in the standard library by using the `Numeric` protocol as a generic constraint.
The following example extends `Sequence` with a method that returns an array with the sequence’s values multiplied by two.
```swift
extension Sequence where Element: Numeric {
    func doublingAll() -> [Element] {
        return map { $0 * 2 }
    }
}
```

With this extension, any sequence with elements that conform to `Numeric` has the `doublingAll()` method. For example, you can double the elements of an array of doubles or a range of integers:
```swift
let observations = [1.5, 2.0, 3.25, 4.875, 5.5]
let doubledObservations = observations.doublingAll()
// doubledObservations == [3.0, 4.0, 6.5, 9.75, 11.0]

let integers = 0..<8
let doubledIntegers = integers.doublingAll()
// doubledIntegers == [0, 2, 4, 6, 8, 10, 12, 14]
```

## Conforming to the Numeric Protocol

To add `Numeric` protocol conformance to your own custom type, implement the required initializer and operators, and provide a `magnitude` property using a type that can represent the magnitude of any value of your custom type.
## Inherits From

[AdditiveArithmetic](https://docs.swift.org/latest/documentation/swift/additivearithmetic) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [ExpressibleByIntegerLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyintegerliteral)
## Inherited By

[BinaryFloatingPoint](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint) · [BinaryInteger](https://docs.swift.org/latest/documentation/swift/binaryinteger) · [FixedWidthInteger](https://docs.swift.org/latest/documentation/swift/fixedwidthinteger) · [FloatingPoint](https://docs.swift.org/latest/documentation/swift/floatingpoint) · [SignedInteger](https://docs.swift.org/latest/documentation/swift/signedinteger) · [SignedNumeric](https://docs.swift.org/latest/documentation/swift/signednumeric) · [UnsignedInteger](https://docs.swift.org/latest/documentation/swift/unsignedinteger)
## Conforming Types

[Double](https://docs.swift.org/latest/documentation/swift/double) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int128](https://docs.swift.org/latest/documentation/swift/int128) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8) · [UInt](https://docs.swift.org/latest/documentation/swift/uint) · [UInt128](https://docs.swift.org/latest/documentation/swift/uint128) · [UInt16](https://docs.swift.org/latest/documentation/swift/uint16) · [UInt32](https://docs.swift.org/latest/documentation/swift/uint32) · [UInt64](https://docs.swift.org/latest/documentation/swift/uint64) · [UInt8](https://docs.swift.org/latest/documentation/swift/uint8)
## Basic Arithmetic

- [AdditiveArithmetic](https://docs.swift.org/latest/documentation/swift/additivearithmetic)
- [SignedNumeric](https://docs.swift.org/latest/documentation/swift/signednumeric)
- [Strideable](https://docs.swift.org/latest/documentation/swift/strideable)