
# max()

Returns the maximum element in the sequence.
```swift
@warn_unqualified_access func max() -> Element?
```

## Return Value

The sequence’s maximum element. If the sequence has no elements, returns `nil`.
## Discussion

This example finds the largest value in an array of height measurements.
```swift
let heights = [67.5, 65.7, 64.3, 61.1, 58.5, 60.3, 64.9]
let greatestHeight = heights.max()
print(greatestHeight)
// Prints "Optional(67.5)"
```

O(*n*), where *n* is the length of the sequence.
## Finding Elements

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/set/subscript(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/set/contains(where:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/set/allsatisfy(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/set/first(where:))
- [firstIndex(of:)](https://docs.swift.org/latest/documentation/swift/set/firstindex(of:))
- [firstIndex(where:)](https://docs.swift.org/latest/documentation/swift/set/firstindex(where:))
- [index(of:)](https://docs.swift.org/latest/documentation/swift/set/index(of:))
- [min()](https://docs.swift.org/latest/documentation/swift/set/min())
- [min(by:)](https://docs.swift.org/latest/documentation/swift/set/min(by:))
- [max(by:)](https://docs.swift.org/latest/documentation/swift/set/max(by:))