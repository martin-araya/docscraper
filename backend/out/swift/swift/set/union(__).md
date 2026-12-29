
# union(\_:)

Returns a new set with the elements of both this set and the given sequence.
```swift
func union<S>(_ other: S) -> Set<Element> where Element == S.Element, S : Sequence
```

## Parameters

A sequence of elements. `other` must be finite.
## Return Value

A new set with the unique elements of this set and `other`.
## Discussion

In the following example, the `attendeesAndVisitors` set is made up of the elements of the `attendees` set and the `visitors` array:
```swift
let attendees: Set = ["Alicia", "Bethany", "Diana"]
let visitors = ["Marcia", "Nathaniel"]
let attendeesAndVisitors = attendees.union(visitors)
print(attendeesAndVisitors)
// Prints "["Diana", "Nathaniel", "Bethany", "Alicia", "Marcia"]"
```

If the set already contains one or more elements that are also in `other`, the existing members are kept. If `other` contains multiple instances of equivalent elements, only the first instance is kept.
```swift
let initialIndices = Set(0..<5)
let expandedIndices = initialIndices.union([2, 3, 6, 6, 7, 7])
print(expandedIndices)
// Prints "[2, 4, 6, 7, 0, 1, 3]"
```

## Combining Sets

- [formUnion(\_:)](https://docs.swift.org/latest/documentation/swift/set/formunion(_:))
- [intersection(\_:)](https://docs.swift.org/latest/documentation/swift/set/intersection(_:)-1zh8f)
- [intersection(\_:)](https://docs.swift.org/latest/documentation/swift/set/intersection(_:)-6uts9)
- [formIntersection(\_:)](https://docs.swift.org/latest/documentation/swift/set/formintersection(_:))
- [symmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/set/symmetricdifference(_:))
- [formSymmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/set/formsymmetricdifference(_:)-22p0m)
- [formSymmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/set/formsymmetricdifference(_:)-5u38b)
- [subtract(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtract(_:)-8gc48)
- [subtract(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtract(_:)-7cd3y)
- [subtracting(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtracting(_:)-3n4lc)
- [subtracting(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtracting(_:)-2qge3)