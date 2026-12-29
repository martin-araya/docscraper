
# PartialRangeThrough

A partial interval up to, and including, an upper bound.
```swift
@frozen struct PartialRangeThrough<Bound> where Bound : Comparable
```

## Overview

You create `PartialRangeThrough` instances by using the prefix closed range operator (prefix `...`).
```swift
let throughFive = ...5.0
```

You can use a `PartialRangeThrough` instance to quickly check if a value is contained in a particular range of values. For example:
```swift
throughFive.contains(4.0)     // true
throughFive.contains(5.0)     // true
throughFive.contains(6.0)     // false
```

You can use a `PartialRangeThrough` instance of a collection’s indices to represent the range from the start of the collection up to, and including, the partial range’s upper bound.
```swift
let numbers = [10, 20, 30, 40, 50, 60, 70]
print(numbers[...3])
// Prints "[10, 20, 30, 40]"
```

## Conforms To

[BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [ConvertibleFromBytes](https://docs.swift.org/latest/documentation/swift/convertiblefrombytes) · [ConvertibleToBytes](https://docs.swift.org/latest/documentation/swift/convertibletobytes) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Decodable](https://docs.swift.org/latest/documentation/swift/decodable) · [Encodable](https://docs.swift.org/latest/documentation/swift/encodable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [RangeExpression](https://docs.swift.org/latest/documentation/swift/rangeexpression) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Range Expressions

- [PartialRangeUpTo](https://docs.swift.org/latest/documentation/swift/partialrangeupto)
- [PartialRangeFrom](https://docs.swift.org/latest/documentation/swift/partialrangefrom)
- [RangeExpression](https://docs.swift.org/latest/documentation/swift/rangeexpression)
- [UnboundedRange\_](https://docs.swift.org/latest/documentation/swift/unboundedrange_)