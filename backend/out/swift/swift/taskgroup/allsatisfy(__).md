
# allSatisfy(\_:)

Returns a Boolean value that indicates whether all elements produced by the asynchronous sequence satisfy the given predicate.
```swift
func allSatisfy(_ predicate: (Element) async throws -> Bool) async rethrows -> Bool
```

## Parameters

A closure that takes an element of the asynchronous sequence as its argument and returns a Boolean value that indicates whether the passed element satisfies a condition.
## Return Value

`true` if the sequence contains only elements that satisfy `predicate`; otherwise, `false`.
## Discussion

In this example, an asynchronous sequence called `Counter` produces `Int` values from `1` to `10`. The `allSatisfy(_:)` method checks to see whether all elements produced by the sequence are less than `10`.
```swift
let allLessThanTen = await Counter(howHigh: 10)
    .allSatisfy { $0 < 10 }
print(allLessThanTen)
// Prints "false"
```

The predicate executes each time the asynchronous sequence produces an element, until either the predicate returns `false` or the sequence ends.
If the asynchronous sequence is empty, this method returns `true`.
## Accessing an Asynchronous Sequence of Results

- [makeAsyncIterator()](https://docs.swift.org/latest/documentation/swift/taskgroup/makeasynciterator())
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
- [min()](https://docs.swift.org/latest/documentation/swift/taskgroup/min())