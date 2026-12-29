
# init(\_:)

Creates a new set from a finite sequence of items.
```swift
init<S>(_ sequence: S) where S : Sequence, Self.Element == S.Element
```

## Parameters

The elements to use as members of the new set.
## Discussion

Use this initializer to create a new set from an existing sequence, like an array or a range:
```swift
let validIndices = Set(0..<7).subtracting([2, 4, 5])
print(validIndices)
// Prints "[6, 0, 1, 3]"
```

## Creating a Set

- [init()](https://docs.swift.org/latest/documentation/swift/set/init())
- [init(minimumCapacity:)](https://docs.swift.org/latest/documentation/swift/set/init(minimumcapacity:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/set/init(_:))