
# CollectionOfOne

A collection containing a single element.
```swift
@frozen struct CollectionOfOne<Element>
```

## Overview

You can use a `CollectionOfOne` instance when you need to efficiently represent a single value as a collection. For example, you can add a single element to an array by using a `CollectionOfOne` instance with the concatenation operator (`+`):
```swift
let a = [1, 2, 3, 4]
let toAdd = 100
let b = a + CollectionOfOne(toAdd)
// b == [1, 2, 3, 4, 100]
```

## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [ConvertibleFromBytes](https://docs.swift.org/latest/documentation/swift/convertiblefrombytes) · [ConvertibleToBytes](https://docs.swift.org/latest/documentation/swift/convertibletobytes) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible) · [CustomReflectable](https://docs.swift.org/latest/documentation/swift/customreflectable) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [MutableCollection](https://docs.swift.org/latest/documentation/swift/mutablecollection) · [RandomAccessCollection](https://docs.swift.org/latest/documentation/swift/randomaccesscollection) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Special-Use Collections

- [repeatElement(\_:count:)](https://docs.swift.org/latest/documentation/swift/repeatelement(_:count:))
- [EmptyCollection](https://docs.swift.org/latest/documentation/swift/emptycollection)
- [KeyValuePairs](https://docs.swift.org/latest/documentation/swift/keyvaluepairs)
- [DictionaryLiteral](https://docs.swift.org/latest/documentation/swift/dictionaryliteral)