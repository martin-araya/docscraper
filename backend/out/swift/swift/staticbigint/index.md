
# StaticBigInt

An immutable arbitrary-precision signed integer.
```swift
@frozen struct StaticBigInt
```

## Overview

`StaticBigInt` is primarily intended to be used as the associated type of an `ExpressibleByIntegerLiteral` conformance.
```swift
extension UInt256: ExpressibleByIntegerLiteral {
    public init(integerLiteral value: StaticBigInt) {
        precondition(
            value.signum() >= 0 && value.bitWidth <= 1 + Self.bitWidth,
            "integer overflow: '\(value)' as '\(Self.self)'"
        )
        self.words = Words()
        for wordIndex in 0..<Words.count {
            self.words[wordIndex] = value[wordIndex]
        }
    }
}
```

## Conforms To

[BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible) · [CustomReflectable](https://docs.swift.org/latest/documentation/swift/customreflectable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [ExpressibleByIntegerLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyintegerliteral) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Value Literals

- [ExpressibleByIntegerLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyintegerliteral)
- [ExpressibleByFloatLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyfloatliteral)
- [ExpressibleByBooleanLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebybooleanliteral)
- [ExpressibleByNilLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebynilliteral)