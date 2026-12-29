
# Float16

A half-precision (16-bit), floating-point value type.
```swift
@frozen struct Float16
```

## Overview

On macOS, `Float16` is only available when targeting Apple silicon. On other supported platforms, `Float16` is available for all architectures. If the specified target supports 16-bit floating point arithmetic directly, those instructions will be used; otherwise Float16 arithmetic will be emulated by the swift compiler and runtime.
## Conforms To

[AdditiveArithmetic](https://docs.swift.org/latest/documentation/swift/additivearithmetic) · [AtomicRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicrepresentable) · [BinaryFloatingPoint](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint) · [BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Comparable](https://docs.swift.org/latest/documentation/swift/comparable) · [ConvertibleFromBytes](https://docs.swift.org/latest/documentation/swift/convertiblefrombytes) · [ConvertibleToBytes](https://docs.swift.org/latest/documentation/swift/convertibletobytes) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible) · [CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible) · [Decodable](https://docs.swift.org/latest/documentation/swift/decodable) · [Encodable](https://docs.swift.org/latest/documentation/swift/encodable) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [ExpressibleByFloatLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyfloatliteral) · [ExpressibleByIntegerLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyintegerliteral) · [FloatingPoint](https://docs.swift.org/latest/documentation/swift/floatingpoint) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [LosslessStringConvertible](https://docs.swift.org/latest/documentation/swift/losslessstringconvertible) · [Numeric](https://docs.swift.org/latest/documentation/swift/numeric) · [SIMDScalar](https://docs.swift.org/latest/documentation/swift/simdscalar) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [SignedNumeric](https://docs.swift.org/latest/documentation/swift/signednumeric) · [Strideable](https://docs.swift.org/latest/documentation/swift/strideable) · [TextOutputStreamable](https://docs.swift.org/latest/documentation/swift/textoutputstreamable)
## Floating-Point Values

- [Float80](https://docs.swift.org/latest/documentation/swift/float80)