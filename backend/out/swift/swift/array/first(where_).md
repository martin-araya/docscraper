
# first(where:)

Returns the first element of the sequence that satisfies the given predicate.
```swift
func first(where predicate: (Element) throws -> Bool) rethrows -> Element?
```

## Parameters

A closure that takes an element of the sequence as its argument and returns a Boolean value indicating whether the element is a match.
## Return Value

The first element of the sequence that satisfies `predicate`, or `nil` if there is no element that satisfies `predicate`.
## Discussion

The following example uses the `first(where:)` method to find the first negative number in an array of integers:
```swift
let numbers = [3, 7, 4, -2, 9, -6, 10, 1]
if let firstNegative = numbers.first(where: { $0 < 0 }) {
    print("The first negative number is \(firstNegative).")
}
// Prints "The first negative number is -2."
```

O(*n*), where *n* is the length of the sequence.
## Finding Elements

- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/array/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/array/contains(where:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/array/allsatisfy(_:))
- [firstIndex(of:)](https://docs.swift.org/latest/documentation/swift/array/firstindex(of:))
- [index(of:)](https://docs.swift.org/latest/documentation/swift/array/index(of:))
- [firstIndex(where:)](https://docs.swift.org/latest/documentation/swift/array/firstindex(where:))
- [last(where:)](https://docs.swift.org/latest/documentation/swift/array/last(where:))
- [lastIndex(of:)](https://docs.swift.org/latest/documentation/swift/array/lastindex(of:))
- [lastIndex(where:)](https://docs.swift.org/latest/documentation/swift/array/lastindex(where:))
- [min()](https://docs.swift.org/latest/documentation/swift/array/min())
- [min(by:)](https://docs.swift.org/latest/documentation/swift/array/min(by:))
- [max()](https://docs.swift.org/latest/documentation/swift/array/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/array/max(by:))