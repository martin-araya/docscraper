
# subtracting(\_:)

Returns a new set containing the elements of this set that do not occur in the given sequence.
```swift
func subtracting<S>(_ other: S) -> Set<Element> where Element == S.Element, S : Sequence
```

## Parameters

A sequence of elements. `other` must be finite.
## Return Value

A new set.
## Discussion

In the following example, the `nonNeighbors` set is made up of the elements of the `employees` set that are not elements of `neighbors`:
```swift
let employees: Set = ["Alicia", "Bethany", "Chris", "Diana", "Eric"]
let neighbors = ["Bethany", "Eric", "Forlani", "Greta"]
let nonNeighbors = employees.subtracting(neighbors)
print(nonNeighbors)
// Prints "["Chris", "Diana", "Alicia"]"
```

## Combining Sets

- [union(\_:)](https://docs.swift.org/latest/documentation/swift/set/union(_:))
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