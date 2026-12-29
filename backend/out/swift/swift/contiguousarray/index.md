
# ContiguousArray

A contiguously stored array.
```swift
@frozen struct ContiguousArray<Element>
```

## Overview

The `ContiguousArray` type is a specialized array that always stores its elements in a contiguous region of memory. This contrasts with `Array`, which can store its elements in either a contiguous region of memory or an `NSArray` instance if its `Element` type is a class or `@objc` protocol.
If your array’s `Element` type is a class or `@objc` protocol and you do not need to bridge the array to `NSArray` or pass the array to Objective-C APIs, using `ContiguousArray` may be more efficient and have more predictable performance than `Array`. If the array’s `Element` type is a struct or enumeration, `Array` and `ContiguousArray` should have similar efficiency.
For more information about using arrays, see `Array` and `ArraySlice`, with which `ContiguousArray` shares most properties and methods.
## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible) · [CustomReflectable](https://docs.swift.org/latest/documentation/swift/customreflectable) · [CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible) · [Decodable](https://docs.swift.org/latest/documentation/swift/decodable) · [Encodable](https://docs.swift.org/latest/documentation/swift/encodable) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [ExpressibleByArrayLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyarrayliteral) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [MutableCollection](https://docs.swift.org/latest/documentation/swift/mutablecollection) · [RandomAccessCollection](https://docs.swift.org/latest/documentation/swift/randomaccesscollection) · [RangeReplaceableCollection](https://docs.swift.org/latest/documentation/swift/rangereplaceablecollection) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Related Array Types

- [ArraySlice](https://docs.swift.org/latest/documentation/swift/arrayslice)