
# CustomPlaygroundQuickLookable

A type that explicitly supplies its own playground Quick Look.
```swift
typealias CustomPlaygroundQuickLookable = _CustomPlaygroundQuickLookable
```

## Discussion

The `CustomPlaygroundQuickLookable` protocol is deprecated, and will be removed from the standard library in a future Swift release. To customize the logging of your type in a playground, conform to the `CustomPlaygroundDisplayConvertible` protocol.
If you need to provide a customized playground representation in Swift 4.0 or Swift 3.2 or earlier, use a conditional compilation block:
```swift
#if swift(>=4.1) || (swift(>=3.3) && !swift(>=4.0))
    // With Swift 4.1 and later (including Swift 3.3 and later),
    // conform to CustomPlaygroundDisplayConvertible.
    extension MyType: CustomPlaygroundDisplayConvertible { /*...*/ }
#else
    // Otherwise, on Swift 4.0 and Swift 3.2 and earlier,
    // conform to CustomPlaygroundQuickLookable.
    extension MyType: CustomPlaygroundQuickLookable { /*...*/ }
#endif
```

## Deprecated Type Aliases

- [ArrayLiteralConvertible](https://docs.swift.org/latest/documentation/swift/arrayliteralconvertible)
- [BidirectionalIndexable](https://docs.swift.org/latest/documentation/swift/bidirectionalindexable)
- [BidirectionalSlice](https://docs.swift.org/latest/documentation/swift/bidirectionalslice)
- [BooleanLiteralConvertible](https://docs.swift.org/latest/documentation/swift/booleanliteralconvertible)
- [ClosedRangeIndex](https://docs.swift.org/latest/documentation/swift/closedrangeindex)
- [DefaultBidirectionalIndices](https://docs.swift.org/latest/documentation/swift/defaultbidirectionalindices)
- [DefaultRandomAccessIndices](https://docs.swift.org/latest/documentation/swift/defaultrandomaccessindices)
- [DictionaryIterator](https://docs.swift.org/latest/documentation/swift/dictionaryiterator)
- [DictionaryLiteralConvertible](https://docs.swift.org/latest/documentation/swift/dictionaryliteralconvertible)
- [EmptyIterator](https://docs.swift.org/latest/documentation/swift/emptyiterator)
- [ExtendedGraphemeClusterLiteralConvertible](https://docs.swift.org/latest/documentation/swift/extendedgraphemeclusterliteralconvertible)
- [FlattenBidirectionalCollectionIndex](https://docs.swift.org/latest/documentation/swift/flattenbidirectionalcollectionindex)
- [FlattenBidirectionalCollection](https://docs.swift.org/latest/documentation/swift/flattenbidirectionalcollection)
- [FlattenCollectionIndex](https://docs.swift.org/latest/documentation/swift/flattencollectionindex)
- [FloatLiteralConvertible](https://docs.swift.org/latest/documentation/swift/floatliteralconvertible)