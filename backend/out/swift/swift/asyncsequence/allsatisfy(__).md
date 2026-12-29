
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
## Finding Elements

- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/contains(where:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/first(where:))
- [min()](https://docs.swift.org/latest/documentation/swift/asyncsequence/min())
- [min(by:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/min(by:))
- [max()](https://docs.swift.org/latest/documentation/swift/asyncsequence/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/max(by:))