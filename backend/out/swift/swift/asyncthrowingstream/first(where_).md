
# first(where:)

Returns the first element of the sequence that satisfies the given predicate.
```swift
func first(where predicate: (Element) async throws -> Bool) async rethrows -> Element?
```

## Parameters

A closure that takes an element of the asynchronous sequence as its argument and returns a Boolean value that indicates whether the element is a match.
## Return Value

The first element of the sequence that satisfies `predicate`, or `nil` if there is no element that satisfies `predicate`.
## Discussion

In this example, an asynchronous sequence called `Counter` produces `Int` values from `1` to `10`. The `first(where:)` method returns the first member of the sequence that’s evenly divisible by both `2` and `3`.
```swift
let divisibleBy2And3 = await Counter(howHigh: 10)
    .first { $0 % 2 == 0 && $0 % 3 == 0 }
print(divisibleBy2And3 ?? "none")
// Prints "6"
```

The predicate executes each time the asynchronous sequence produces an element, until either the predicate finds a match or the sequence ends.
## Finding Elements

- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/contains(where:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/allsatisfy(_:))
- [min()](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/min())
- [min(by:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/min(by:))
- [max()](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/max(by:))