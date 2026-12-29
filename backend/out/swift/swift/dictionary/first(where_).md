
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

- [contains(where:)](https://docs.swift.org/latest/documentation/swift/dictionary/contains(where:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/allsatisfy(_:))
- [firstIndex(where:)](https://docs.swift.org/latest/documentation/swift/dictionary/firstindex(where:))
- [min(by:)](https://docs.swift.org/latest/documentation/swift/dictionary/min(by:))
- [max(by:)](https://docs.swift.org/latest/documentation/swift/dictionary/max(by:))
- [indices](https://docs.swift.org/latest/documentation/swift/dictionary/indices)
- [Dictionary.Element](https://docs.swift.org/latest/documentation/swift/dictionary/element)