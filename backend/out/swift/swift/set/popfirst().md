
# popFirst()

Removes and returns the first element of the set.
```swift
mutating func popFirst() -> Element?
```

## Return Value

A member of the set. If the set is empty, returns `nil`.
## Discussion

Because a set is not an ordered collection, the “first” element may not be the first element that was added to the set.
## Excluding Elements

- [drop(while:)](https://docs.swift.org/latest/documentation/swift/set/drop(while:))
- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/set/dropfirst(_:))
- [dropLast(\_:)](https://docs.swift.org/latest/documentation/swift/set/droplast(_:))