
# IndexingIterator

A type that iterates over a collection using its indices.
```swift
@frozen struct IndexingIterator<Elements> where Elements : Collection
```

## Overview

The `IndexingIterator` type is the default iterator for any collection that doesn’t declare its own. It acts as an iterator by using a collection’s indices to step over each value in the collection. Most collections in the standard library use `IndexingIterator` as their iterator.
By default, any custom collection type you create will inherit a `makeIterator()` method that returns an `IndexingIterator` instance, making it unnecessary to declare your own. When creating a custom collection type, add the minimal requirements of the `Collection` protocol: starting and ending indices and a subscript for accessing elements. With those elements defined, the inherited `makeIterator()` method satisfies the requirements of the `Sequence` protocol.
Here’s an example of a type that declares the minimal requirements for a collection. The `CollectionOfTwo` structure is a fixed-size collection that always holds two elements of a specific type.
```swift
struct CollectionOfTwo<Element>: Collection {
    let elements: (Element, Element)

    init(_ first: Element, _ second: Element) {
        self.elements = (first, second)
    }

    var startIndex: Int { return 0 }
    var endIndex: Int   { return 2 }

    subscript(index: Int) -> Element {
        switch index {
        case 0: return elements.0
        case 1: return elements.1
        default: fatalError("Index out of bounds.")
        }
    }

    func index(after i: Int) -> Int {
        precondition(i < endIndex, "Can't advance beyond endIndex")
        return i + 1
    }
}
```

Because `CollectionOfTwo` doesn’t define its own `makeIterator()` method or `Iterator` associated type, it uses the default iterator type, `IndexingIterator`. This example shows how a `CollectionOfTwo` instance can be created holding the values of a point, and then iterated over using a `for`-`in` loop.
```swift
let point = CollectionOfTwo(15.0, 20.0)
for element in point {
    print(element)
}
// Prints "15.0"
// Prints "20.0"
```

## Conforms To

[Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [IteratorProtocol](https://docs.swift.org/latest/documentation/swift/iteratorprotocol) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Indices and Iterators

- [IteratorSequence](https://docs.swift.org/latest/documentation/swift/iteratorsequence)
- [EnumeratedIterator](https://docs.swift.org/latest/documentation/swift/enumeratediterator)
- [SetIterator](https://docs.swift.org/latest/documentation/swift/setiterator)
- [StrideThroughIterator](https://docs.swift.org/latest/documentation/swift/stridethroughiterator)
- [StrideToIterator](https://docs.swift.org/latest/documentation/swift/stridetoiterator)