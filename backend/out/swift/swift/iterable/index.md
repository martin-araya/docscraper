
# Iterable

A type that provides sequential, borrowing access to its elements.
```swift
protocol Iterable<Element, Failure> : ~Copyable, ~Escapable
```

## Inherited By

[CxxIterable](https://docs.swift.org/latest/documentation/cxx/cxxiterable)
## Conforming Types

[InlineArray](https://docs.swift.org/latest/documentation/swift/inlinearray) · [MutableRawSpan](https://docs.swift.org/latest/documentation/swift/mutablerawspan) · [MutableSpan](https://docs.swift.org/latest/documentation/swift/mutablespan) · [OutputRawSpan](https://docs.swift.org/latest/documentation/swift/outputrawspan) · [OutputSpan](https://docs.swift.org/latest/documentation/swift/outputspan) · [RawSpan](https://docs.swift.org/latest/documentation/swift/rawspan) · [Span](https://docs.swift.org/latest/documentation/swift/span) · [UniqueArray](https://docs.swift.org/latest/documentation/swift/uniquearray)
## Borrowing Iteration

- [BorrowingIteratorProtocol](https://docs.swift.org/latest/documentation/swift/borrowingiteratorprotocol)
- [BorrowingIteratorAdapter](https://docs.swift.org/latest/documentation/swift/borrowingiteratoradapter)