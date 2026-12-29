
# BinaryFloatingPoint

A radix-2 (binary) floating-point type.
```swift
protocol BinaryFloatingPoint : ExpressibleByFloatLiteral, FloatingPoint
```

## Overview

The `BinaryFloatingPoint` protocol extends the `FloatingPoint` protocol with operations specific to floating-point binary types, as defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933). `BinaryFloatingPoint` is implemented in the standard library by `Float`, `Double`, and `Float80` where available.
## Inherits From

[AdditiveArithmetic](https://docs.swift.org/latest/documentation/swift/additivearithmetic) · [Comparable](https://docs.swift.org/latest/documentation/swift/comparable) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [ExpressibleByFloatLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyfloatliteral) · [ExpressibleByIntegerLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyintegerliteral) · [FloatingPoint](https://docs.swift.org/latest/documentation/swift/floatingpoint) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [Numeric](https://docs.swift.org/latest/documentation/swift/numeric) · [SignedNumeric](https://docs.swift.org/latest/documentation/swift/signednumeric) · [Strideable](https://docs.swift.org/latest/documentation/swift/strideable)
## Conforming Types

[Double](https://docs.swift.org/latest/documentation/swift/double) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80)
## Floating Point

- [FloatingPoint](https://docs.swift.org/latest/documentation/swift/floatingpoint)