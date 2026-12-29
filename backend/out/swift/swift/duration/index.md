
# Duration

A representation of high precision time.
```swift
@frozen struct Duration
```

## Overview

`Duration` represents an elapsed time value with high precision in an integral form. It may be used for measurements of varying clock sources. In those cases it represents the elapsed time measured by that clock. Calculations using `Duration` may span from a negative value to a positive value and have a suitable range to at least cover attosecond scale for both small elapsed durations like sub-second precision to durations that span centuries.
Typical construction of `Duration` values should be created via the static methods for specific time values.
```swift
 var d: Duration = .seconds(3)
 d += .milliseconds(33)
 print(d) // 3.033 seconds
```

`Duration` itself does not ferry any additional information other than the temporal measurement component; specifically leap seconds should be represented as an additional accessor since that is specific only to certain clock implementations.
## Conforms To

[AdditiveArithmetic](https://docs.swift.org/latest/documentation/swift/additivearithmetic) · [AtomicRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicrepresentable) · [BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Comparable](https://docs.swift.org/latest/documentation/swift/comparable) · [ConvertibleFromBytes](https://docs.swift.org/latest/documentation/swift/convertiblefrombytes) · [ConvertibleToBytes](https://docs.swift.org/latest/documentation/swift/convertibletobytes) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible) · [Decodable](https://docs.swift.org/latest/documentation/swift/decodable) · [DurationProtocol](https://docs.swift.org/latest/documentation/swift/durationprotocol) · [Encodable](https://docs.swift.org/latest/documentation/swift/encodable) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Durations

- [DurationProtocol](https://docs.swift.org/latest/documentation/swift/durationprotocol)