
# last(where:)

Returns the last element of the sequence that satisfies the given predicate.
```swift
func last(where predicate: (Element) throws -> Bool) rethrows -> Element?
```

## Parameters

A closure that takes an element of the sequence as its argument and returns a Boolean value indicating whether the element is a match.
## Return Value

The last element of the sequence that satisfies `predicate`, or `nil` if there is no element that satisfies `predicate`.
## Discussion

This example uses the `last(where:)` method to find the last negative number in an array of integers:
```swift
let numbers = [3, 7, 4, -2, 9, -6, 10, 1]
if let lastNegative = numbers.last(where: { $0 < 0 }) {
    print("The last negative number is \(lastNegative).")
}
// Prints "The last negative number is -6."
```

O(*n*), where *n* is the length of the collection.
## Finding Characters

- [characters](https://docs.swift.org/latest/documentation/swift/string/characters)
- [utf8Span](https://docs.swift.org/latest/documentation/swift/string/utf8span)
- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/string/contains(_:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/string/allsatisfy(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/string/contains(where:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/string/first(where:))
- [firstIndex(of:)](https://docs.swift.org/latest/documentation/swift/string/firstindex(of:))
- [firstIndex(where:)](https://docs.swift.org/latest/documentation/swift/string/firstindex(where:))
- [lastIndex(of:)](https://docs.swift.org/latest/documentation/swift/string/lastindex(of:))
- [lastIndex(where:)](https://docs.swift.org/latest/documentation/swift/string/lastindex(where:))
- [max()](https://docs.swift.org/latest/documentation/swift/string/max())
- [max(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/max(_:_:))
- [max(by:)](https://docs.swift.org/latest/documentation/swift/string/max(by:))
- [min()](https://docs.swift.org/latest/documentation/swift/string/min())
- [min(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/min(_:_:))