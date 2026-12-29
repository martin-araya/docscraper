
# SignedNumeric

A numeric type with a negation operation.
```swift
protocol SignedNumeric : Numeric
```

## Overview

The `SignedNumeric` protocol extends the operations defined by the `Numeric` protocol to include a value’s additive inverse.
## Conforming to the SignedNumeric Protocol

Because the `SignedNumeric` protocol provides default implementations of both of its required methods, you don’t need to do anything beyond declaring conformance to the protocol and ensuring that the values of your type support negation. To customize your type’s implementation, provide your own mutating `negate()` method.
When the additive inverse of a value is unrepresentable in a conforming type, the operation should either trap or return an exceptional value. For example, using the negation operator (prefix `-`) with `Int.min` results in a runtime error.
```swift
let x = Int.min
let y = -x
// Overflow error
```

## Inherits From

[AdditiveArithmetic](https://docs.swift.org/latest/documentation/swift/additivearithmetic) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [ExpressibleByIntegerLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyintegerliteral) · [Numeric](https://docs.swift.org/latest/documentation/swift/numeric)
## Inherited By

[BinaryFloatingPoint](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint) · [FloatingPoint](https://docs.swift.org/latest/documentation/swift/floatingpoint) · [SignedInteger](https://docs.swift.org/latest/documentation/swift/signedinteger)
## Conforming Types

[Double](https://docs.swift.org/latest/documentation/swift/double) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int128](https://docs.swift.org/latest/documentation/swift/int128) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8)
## Basic Arithmetic

- [AdditiveArithmetic](https://docs.swift.org/latest/documentation/swift/additivearithmetic)
- [Numeric](https://docs.swift.org/latest/documentation/swift/numeric)
- [Strideable](https://docs.swift.org/latest/documentation/swift/strideable)