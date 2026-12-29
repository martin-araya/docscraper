
# intersection(\_:)

Returns a new set with the elements that are common to both this set and the given sequence.
```swift
func intersection<S>(_ other: S) -> Set<Element> where Element == S.Element, S : Sequence
```

## Parameters

A sequence of elements. `other` must be finite.
## Return Value

A new set.
## Discussion

In the following example, the `bothNeighborsAndEmployees` set is made up of the elements that are in *both* the `employees` and `neighbors` sets. Elements that are in only one or the other are left out of the result of the intersection.
```swift
let employees: Set = ["Alicia", "Bethany", "Chris", "Diana", "Eric"]
let neighbors = ["Bethany", "Eric", "Forlani", "Greta"]
let bothNeighborsAndEmployees = employees.intersection(neighbors)
print(bothNeighborsAndEmployees)
// Prints "["Bethany", "Eric"]"
```

## Combining Sets

- [union(\_:)](https://docs.swift.org/latest/documentation/swift/set/union(_:))
- [formUnion(\_:)](https://docs.swift.org/latest/documentation/swift/set/formunion(_:))
- [intersection(\_:)](https://docs.swift.org/latest/documentation/swift/set/intersection(_:)-1zh8f)
- [formIntersection(\_:)](https://docs.swift.org/latest/documentation/swift/set/formintersection(_:))
- [symmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/set/symmetricdifference(_:))
- [formSymmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/set/formsymmetricdifference(_:)-22p0m)
- [formSymmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/set/formsymmetricdifference(_:)-5u38b)
- [subtract(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtract(_:)-8gc48)
- [subtract(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtract(_:)-7cd3y)
- [subtracting(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtracting(_:)-3n4lc)
- [subtracting(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtracting(_:)-2qge3)