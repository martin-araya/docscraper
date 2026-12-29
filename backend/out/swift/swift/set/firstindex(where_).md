
# firstIndex(where:)

Returns the first index in which an element of the collection satisfies the given predicate.
```swift
func firstIndex(where predicate: (Element) throws -> Bool) rethrows -> Index?
```

## Parameters

A closure that takes an element as its argument and returns a Boolean value that indicates whether the passed element represents a match.
## Return Value

The index of the first element for which `predicate` returns `true`. If no elements in the collection satisfy the given predicate, returns `nil`.
## Discussion

You can use the predicate to find an element of a type that doesn’t conform to the `Equatable` protocol or to find an element that matches particular criteria. Here’s an example that finds a student name that begins with the letter “A”:
```swift
let students = ["Kofi", "Abena", "Peter", "Kweku", "Akosua"]
if let i = students.firstIndex(where: { $0.hasPrefix("A") }) {
    print("\(students[i]) starts with 'A'!")
}
// Prints "Abena starts with 'A'!"
```

O(*n*), where *n* is the length of the collection.
## Finding Elements

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/set/subscript(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/set/contains(where:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/set/allsatisfy(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/set/first(where:))
- [firstIndex(of:)](https://docs.swift.org/latest/documentation/swift/set/firstindex(of:))
- [index(of:)](https://docs.swift.org/latest/documentation/swift/set/index(of:))
- [min()](https://docs.swift.org/latest/documentation/swift/set/min())
- [min(by:)](https://docs.swift.org/latest/documentation/swift/set/min(by:))
- [max()](https://docs.swift.org/latest/documentation/swift/set/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/set/max(by:))