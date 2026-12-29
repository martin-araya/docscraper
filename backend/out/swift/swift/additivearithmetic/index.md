
# AdditiveArithmetic

A type with values that support addition and subtraction.
```swift
protocol AdditiveArithmetic : Equatable
```

## Overview

The `AdditiveArithmetic` protocol provides a suitable basis for additive arithmetic on scalar values, such as integers and floating-point numbers, or vectors. You can write generic methods that operate on any numeric type in the standard library by using the `AdditiveArithmetic` protocol as a generic constraint.
The following code declares a method that calculates the total of any sequence with `AdditiveArithmetic` elements.
```swift
extension Sequence where Element: AdditiveArithmetic {
    func sum() -> Element {
        return reduce(.zero, +)
    }
}
```

The `sum()` method is now available on any sequence with values that conform to `AdditiveArithmetic`, whether it is an array of `Double` or a range of `Int`.
```swift
let arraySum = [1.1, 2.2, 3.3, 4.4, 5.5].sum()
// arraySum == 16.5

let rangeSum = (1..<10).sum()
// rangeSum == 45
```

## Conforming to the AdditiveArithmetic Protocol

To add `AdditiveArithmetic` protocol conformance to your own custom type, implement the required operators, and provide a static `zero` property.
## Inherits From

[Equatable](https://docs.swift.org/latest/documentation/swift/equatable)
## Inherited By

[BinaryFloatingPoint](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint) · [BinaryInteger](https://docs.swift.org/latest/documentation/swift/binaryinteger) · [DurationProtocol](https://docs.swift.org/latest/documentation/swift/durationprotocol) · [FixedWidthInteger](https://docs.swift.org/latest/documentation/swift/fixedwidthinteger) · [FloatingPoint](https://docs.swift.org/latest/documentation/swift/floatingpoint) · [Numeric](https://docs.swift.org/latest/documentation/swift/numeric) · [SignedInteger](https://docs.swift.org/latest/documentation/swift/signedinteger) · [SignedNumeric](https://docs.swift.org/latest/documentation/swift/signednumeric) · [UnsignedInteger](https://docs.swift.org/latest/documentation/swift/unsignedinteger)
## Conforming Types

[AnyDerivative](https://docs.swift.org/latest/documentation/_differentiation/anyderivative) · [Array.DifferentiableView](https://docs.swift.org/latest/documentation/swift/array/differentiableview) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [Duration](https://docs.swift.org/latest/documentation/swift/duration) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int128](https://docs.swift.org/latest/documentation/swift/int128) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8) · [Optional.TangentVector](https://docs.swift.org/latest/documentation/swift/optional/tangentvector) · [SIMD16](https://docs.swift.org/latest/documentation/swift/simd16) · [SIMD2](https://docs.swift.org/latest/documentation/swift/simd2) · [SIMD3](https://docs.swift.org/latest/documentation/swift/simd3) · [SIMD32](https://docs.swift.org/latest/documentation/swift/simd32) · [SIMD4](https://docs.swift.org/latest/documentation/swift/simd4) · [SIMD64](https://docs.swift.org/latest/documentation/swift/simd64) · [SIMD8](https://docs.swift.org/latest/documentation/swift/simd8) · [UInt](https://docs.swift.org/latest/documentation/swift/uint) · [UInt128](https://docs.swift.org/latest/documentation/swift/uint128) · [UInt16](https://docs.swift.org/latest/documentation/swift/uint16) · [UInt32](https://docs.swift.org/latest/documentation/swift/uint32) · [UInt64](https://docs.swift.org/latest/documentation/swift/uint64) · [UInt8](https://docs.swift.org/latest/documentation/swift/uint8)
## Basic Arithmetic

- [Numeric](https://docs.swift.org/latest/documentation/swift/numeric)
- [SignedNumeric](https://docs.swift.org/latest/documentation/swift/signednumeric)
- [Strideable](https://docs.swift.org/latest/documentation/swift/strideable)