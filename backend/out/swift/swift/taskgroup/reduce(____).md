
# reduce(\_:\_:)

Returns the result of combining the elements of the asynchronous sequence using the given closure.
```swift
func reduce<Result>(_ initialResult: Result, _ nextPartialResult: (_ partialResult: Result, Element) async throws -> Result) async rethrows -> Result
```

## Parameters

The value to use as the initial accumulating value. The `nextPartialResult` closure receives `initialResult` the first time the closure runs.
A closure that combines an accumulating value and an element of the asynchronous sequence into a new accumulating value, for use in the next call of the `nextPartialResult` closure or returned to the caller.
## Return Value

The final accumulated value. If the sequence has no elements, the result is `initialResult`.
## Discussion

Use the `reduce(_:_:)` method to produce a single value from the elements of an entire sequence. For example, you can use this method on an sequence of numbers to find their sum or product.
The `nextPartialResult` closure executes sequentially with an accumulating value initialized to `initialResult` and each element of the sequence.
In this example, an asynchronous sequence called `Counter` produces `Int` values from `1` to `4`. The `reduce(_:_:)` method sums the values received from the asynchronous sequence.
```swift
let sum = await Counter(howHigh: 4)
    .reduce(0) {
        $0 + $1
    }
print(sum)
// Prints "10"
```

## Accessing an Asynchronous Sequence of Results

- [makeAsyncIterator()](https://docs.swift.org/latest/documentation/swift/taskgroup/makeasynciterator())
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/allsatisfy(_:))
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/compactmap(_:)-944od)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/compactmap(_:)-7mgj1)
- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/taskgroup/contains(where:))
- [drop(while:)](https://docs.swift.org/latest/documentation/swift/taskgroup/drop(while:))
- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/dropfirst(_:))
- [filter(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/filter(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/taskgroup/first(where:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/flatmap(_:)-vhi3)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/map(_:)-58nsr)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/map(_:)-4a4kq)
- [max()](https://docs.swift.org/latest/documentation/swift/taskgroup/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/taskgroup/max(by:))