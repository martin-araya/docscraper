
# Range

A half-open interval from a lower bound up to, but not including, an upper bound.
```swift
@frozen struct Range<Bound> where Bound : Comparable
```

## Overview

You create a `Range` instance by using the half-open range operator (`..<`).
```swift
let underFive = 0.0..<5.0
```

You can use a `Range` instance to quickly check if a value is contained in a particular range of values. For example:
```swift
underFive.contains(3.14)
// true
underFive.contains(6.28)
// false
underFive.contains(5.0)
// false
```

`Range` instances can represent an empty interval, unlike `ClosedRange`.
```swift
let empty = 0.0..<0.0
empty.contains(0.0)
// false
empty.isEmpty
// true
```

## Using a Range as a Collection of Consecutive Values

When a range uses integers as its lower and upper bounds, or any other type that conforms to the `Strideable` protocol with an integer stride, you can use that range in a `for`-`in` loop or with any sequence or collection method. The elements of the range are the consecutive values from its lower bound up to, but not including, its upper bound.
```swift
for n in 3..<5 {
    print(n)
}
// Prints "3"
// Prints "4"
```

Because floating-point types such as `Float` and `Double` are their own `Stride` types, they cannot be used as the bounds of a countable range. If you need to iterate over consecutive floating-point values, see the `stride(from:to:by:)` function.
## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [ConvertibleToBytes](https://docs.swift.org/latest/documentation/swift/convertibletobytes) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible) · [CustomReflectable](https://docs.swift.org/latest/documentation/swift/customreflectable) · [CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible) · [Decodable](https://docs.swift.org/latest/documentation/swift/decodable) · [Encodable](https://docs.swift.org/latest/documentation/swift/encodable) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [RandomAccessCollection](https://docs.swift.org/latest/documentation/swift/randomaccesscollection) · [RangeExpression](https://docs.swift.org/latest/documentation/swift/rangeexpression) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Ranges

- [..\<(\_:\_:)](https://docs.swift.org/latest/documentation/swift/comparable/'.._(_:_:))
- [RangeSet](https://docs.swift.org/latest/documentation/swift/rangeset)
- [...(\_:\_:)](https://docs.swift.org/latest/documentation/swift/comparable/'...(_:_:))
- [ClosedRange](https://docs.swift.org/latest/documentation/swift/closedrange)