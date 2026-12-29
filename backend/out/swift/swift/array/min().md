
# min()

Returns the minimum element in the sequence.
```swift
@warn_unqualified_access func min() -> Element?
```

## Return Value

The sequence’s minimum element. If the sequence has no elements, returns `nil`.
## Discussion

This example finds the smallest value in an array of height measurements.
```swift
let heights = [67.5, 65.7, 64.3, 61.1, 58.5, 60.3, 64.9]
let lowestHeight = heights.min()
print(lowestHeight)
// Prints "Optional(58.5)"
```

O(*n*), where *n* is the length of the sequence.
## Finding Elements

- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/array/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/array/contains(where:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/array/allsatisfy(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/array/first(where:))
- [firstIndex(of:)](https://docs.swift.org/latest/documentation/swift/array/firstindex(of:))
- [index(of:)](https://docs.swift.org/latest/documentation/swift/array/index(of:))
- [firstIndex(where:)](https://docs.swift.org/latest/documentation/swift/array/firstindex(where:))
- [last(where:)](https://docs.swift.org/latest/documentation/swift/array/last(where:))
- [lastIndex(of:)](https://docs.swift.org/latest/documentation/swift/array/lastindex(of:))
- [lastIndex(where:)](https://docs.swift.org/latest/documentation/swift/array/lastindex(where:))
- [min(by:)](https://docs.swift.org/latest/documentation/swift/array/min(by:))
- [max()](https://docs.swift.org/latest/documentation/swift/array/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/array/max(by:))