
# min()

Returns the minimum element in an asynchronous sequence of comparable elements.
```swift
@warn_unqualified_access func min() async rethrows -> Element?
```

## Return Value

The sequence’s minimum element. If the sequence has no elements, returns `nil`.
## Discussion

In this example, an asynchronous sequence called `Counter` produces `Int` values from `1` to `10`. The `min()` method returns the minimum value of the sequence.
```swift
let min = await Counter(howHigh: 10)
    .min()
print(min ?? "none")
// Prints "1"
```

## Finding Elements

- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/asyncstream/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/asyncstream/contains(where:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/asyncstream/allsatisfy(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/asyncstream/first(where:))
- [min(by:)](https://docs.swift.org/latest/documentation/swift/asyncstream/min(by:))
- [max()](https://docs.swift.org/latest/documentation/swift/asyncstream/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/asyncstream/max(by:))