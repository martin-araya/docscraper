
# filter(\_:)

Creates an asynchronous sequence that contains, in order, the elements of the base sequence that satisfy the given predicate.
```swift
@preconcurrency func filter(_ isIncluded: @Sendable @escaping (Element) async -> Bool) -> AsyncFilterSequence<Self>
```

## Parameters

A closure that takes an element of the asynchronous sequence as its argument and returns a Boolean value that indicates whether to include the element in the filtered sequence.
## Return Value

An asynchronous sequence that contains, in order, the elements of the base sequence that satisfy the given predicate.
## Discussion

In this example, an asynchronous sequence called `Counter` produces `Int` values from `1` to `10`. The `filter(_:)` method returns `true` for even values and `false` for odd values, thereby filtering out the odd values:
```swift
let stream = Counter(howHigh: 10)
    .filter { $0 % 2 == 0 }
for await number in stream {
    print(number, terminator: " ")
}
// Prints "2 4 6 8 10 "
```

## Accessing an Asynchronous Sequence of Results

- [makeAsyncIterator()](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/makeasynciterator())
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/allsatisfy(_:))
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/compactmap(_:)-944nh)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/compactmap(_:)-7mgi5)
- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/contains(where:))
- [drop(while:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/drop(while:))
- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/dropfirst(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/first(where:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/flatmap(_:)-dwsi)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/flatmap(_:)-319er)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/flatmap(_:)-8ved0)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/flatmap(_:)-vhiz)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/map(_:)-58nrv)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/map(_:)-4a4ju)