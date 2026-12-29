
# reduce(into:\_:)

Returns the result of combining the elements of the asynchronous sequence using the given closure, given a mutable initial value.
```swift
func reduce<Result>(into initialResult: Result, _ updateAccumulatingResult: (_ partialResult: inout Result, Element) async throws -> Void) async rethrows -> Result
```

## Parameters

The value to use as the initial accumulating value. The `nextPartialResult` closure receives `initialResult` the first time the closure executes.
A closure that combines an accumulating value and an element of the asynchronous sequence into a new accumulating value, for use in the next call of the `nextPartialResult` closure or returned to the caller.
## Return Value

The final accumulated value. If the sequence has no elements, the result is `initialResult`.
## Discussion

Use the `reduce(into:_:)` method to produce a single value from the elements of an entire sequence. For example, you can use this method on a sequence of numbers to find their sum or product.
The `updateAccumulatingResult` closure executes sequentially with an accumulating value initialized to `initialResult` and each element of the sequence.
Prefer this method over `reduce(_:_:)` for efficiency when the result is a copy-on-write type, for example an `Array` or `Dictionary`.
## Transforming a Sequence

- [map(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/map(_:)-1q1k3)
- [AsyncMapSequence](https://docs.swift.org/latest/documentation/swift/asyncmapsequence)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/map(_:)-70wgb)
- [AsyncThrowingMapSequence](https://docs.swift.org/latest/documentation/swift/asyncthrowingmapsequence)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/compactmap(_:)-gfdq)
- [AsyncCompactMapSequence](https://docs.swift.org/latest/documentation/swift/asynccompactmapsequence)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/compactmap(_:)-1f8zn)
- [AsyncThrowingCompactMapSequence](https://docs.swift.org/latest/documentation/swift/asyncthrowingcompactmapsequence)
- [AsyncFlatMapSequence](https://docs.swift.org/latest/documentation/swift/asyncflatmapsequence)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-5rn1j)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-54rrt)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-4bl9a)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-5j8ra)
- [AsyncThrowingFlatMapSequence](https://docs.swift.org/latest/documentation/swift/asyncthrowingflatmapsequence)
- [reduce(\_:\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/reduce(_:_:))