
# max()

Returns the maximum element in an asynchronous sequence of comparable elements.
```swift
@warn_unqualified_access func max() async rethrows -> Element?
```

## Return Value

The sequence’s maximum element. If the sequence has no elements, returns `nil`.
## Discussion

In this example, an asynchronous sequence called `Counter` produces `Int` values from `1` to `10`. The `max()` method returns the max value of the sequence.
```swift
let max = await Counter(howHigh: 10)
    .max()
print(max ?? "none")
// Prints "10"
```

## Finding Elements

- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/contains(where:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/allsatisfy(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/first(where:))
- [min()](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/min())
- [min(by:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/min(by:))
- [max(by:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/max(by:))