
# flatMap(\_:)

Creates an asynchronous sequence that concatenates the results of calling the given transformation with each element of this sequence.
```swift
@preconcurrency func flatMap<SegmentOfResult>(_ transform: @Sendable @escaping (Element) async -> SegmentOfResult) -> AsyncFlatMapSequence<Self, SegmentOfResult> where SegmentOfResult : AsyncSequence, Self.Failure == Never, SegmentOfResult.Failure == Never
```

## Parameters

A mapping closure. `transform` accepts an element of this sequence as its parameter and returns an `AsyncSequence`.
## Return Value

A single, flattened asynchronous sequence that contains all elements in all the asynchronous sequences produced by `transform`.
## Discussion

Use this method to receive a single-level asynchronous sequence when your transformation produces an asynchronous sequence for each element.
In this example, an asynchronous sequence called `Counter` produces `Int` values from `1` to `5`. The transforming closure takes the received `Int` and returns a new `Counter` that counts that high. For example, when the transform receives `3` from the base sequence, it creates a new `Counter` that produces the values `1`, `2`, and `3`. The `flatMap(_:)` method “flattens” the resulting sequence-of-sequences into a single `AsyncSequence`.
```swift
let stream = Counter(howHigh: 5)
    .flatMap { Counter(howHigh: $0) }
for await number in stream {
    print(number, terminator: " ")
}
// Prints "1 1 2 1 2 3 1 2 3 4 1 2 3 4 5 "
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
- [filter(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/filter(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/first(where:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/flatmap(_:)-dwsi)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/flatmap(_:)-8ved0)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/flatmap(_:)-vhiz)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/map(_:)-58nrv)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/map(_:)-4a4ju)