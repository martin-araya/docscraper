
# lastIndex(where:)

Returns the index of the last element in the collection that matches the given predicate.
```swift
func lastIndex(where predicate: (Element) throws -> Bool) rethrows -> Index?
```

## Parameters

A closure that takes an element as its argument and returns a Boolean value that indicates whether the passed element represents a match.
## Return Value

The index of the last element in the collection that matches `predicate`, or `nil` if no elements match.
## Discussion

You can use the predicate to find an element of a type that doesn’t conform to the `Equatable` protocol or to find an element that matches particular criteria. This example finds the index of the last name that begins with the letter *A:*
```swift
let students = ["Kofi", "Abena", "Peter", "Kweku", "Akosua"]
if let i = students.lastIndex(where: { $0.hasPrefix("A") }) {
    print("\(students[i]) starts with 'A'!")
}
// Prints "Akosua starts with 'A'!"
```

O(*n*), where *n* is the length of the collection.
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
- [min()](https://docs.swift.org/latest/documentation/swift/array/min())
- [min(by:)](https://docs.swift.org/latest/documentation/swift/array/min(by:))
- [max()](https://docs.swift.org/latest/documentation/swift/array/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/array/max(by:))