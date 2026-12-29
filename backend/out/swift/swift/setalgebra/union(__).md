
# union(\_:)

Returns a new set with the elements of both this and the given set.
```swift
func union(_ other: Self) -> Self
```

## Parameters

A set of the same type as the current set.
## Return Value

A new set with the unique elements of this set and `other`.
## Discussion

In the following example, the `attendeesAndVisitors` set is made up of the elements of the `attendees` and `visitors` sets:
```swift
let attendees: Set = ["Alicia", "Bethany", "Diana"]
let visitors = ["Marcia", "Nathaniel"]
let attendeesAndVisitors = attendees.union(visitors)
print(attendeesAndVisitors)
// Prints "["Diana", "Nathaniel", "Bethany", "Alicia", "Marcia"]"
```

If the set already contains one or more elements that are also in `other`, the existing members are kept.
```swift
let initialIndices = Set(0..<5)
let expandedIndices = initialIndices.union([2, 3, 6, 7])
print(expandedIndices)
// Prints "[2, 4, 6, 7, 0, 1, 3]"
```

If this set and `other` contain elements that are equal but distinguishable (e.g. via `===`), which of these elements is present in the result is unspecified.
## Combining Sets

- [formUnion(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formunion(_:))
- [intersection(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/intersection(_:))
- [formIntersection(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formintersection(_:))
- [symmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/symmetricdifference(_:))
- [formSymmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formsymmetricdifference(_:))