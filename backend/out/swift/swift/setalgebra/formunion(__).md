
# formUnion(\_:)

Adds the elements of the given set to the set.
```swift
mutating func formUnion(_ other: Self)
```

## Parameters

A set of the same type as the current set.
## Discussion

In the following example, the elements of the `visitors` set are added to the `attendees` set:
```swift
var attendees: Set = ["Alicia", "Bethany", "Diana"]
let visitors: Set = ["Diana", "Marcia", "Nathaniel"]
attendees.formUnion(visitors)
print(attendees)
// Prints "["Diana", "Nathaniel", "Bethany", "Alicia", "Marcia"]"
```

If the set already contains one or more elements that are also in `other`, the existing members are kept.
```swift
var initialIndices = Set(0..<5)
initialIndices.formUnion([2, 3, 6, 7])
print(initialIndices)
// Prints "[2, 4, 6, 7, 0, 1, 3]"
```

## Combining Sets

- [union(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/union(_:))
- [intersection(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/intersection(_:))
- [formIntersection(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formintersection(_:))
- [symmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/symmetricdifference(_:))
- [formSymmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formsymmetricdifference(_:))