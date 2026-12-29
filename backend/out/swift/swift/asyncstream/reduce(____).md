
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

## Transforming a Sequence

- [map(\_:)](https://docs.swift.org/latest/documentation/swift/asyncstream/map(_:)-58nsf)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/asyncstream/map(_:)-4a4la)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncstream/compactmap(_:)-7mgjd)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncstream/compactmap(_:)-944op)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncstream/flatmap(_:)-vhhr)
- [reduce(into:\_:)](https://docs.swift.org/latest/documentation/swift/asyncstream/reduce(into:_:))