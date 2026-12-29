
# intersection(\_:)

Returns a new set with the elements that are common to both this set and the given set.
```swift
func intersection(_ other: Self) -> Self
```

## Parameters

A set of the same type as the current set.
## Return Value

A new set.
## Discussion

In the following example, the `bothNeighborsAndEmployees` set is made up of the elements that are in *both* the `employees` and `neighbors` sets. Elements that are in only one or the other are left out of the result of the intersection.
```swift
let employees: Set = ["Alicia", "Bethany", "Chris", "Diana", "Eric"]
let neighbors: Set = ["Bethany", "Eric", "Forlani", "Greta"]
let bothNeighborsAndEmployees = employees.intersection(neighbors)
print(bothNeighborsAndEmployees)
// Prints "["Bethany", "Eric"]"
```

If this set and `other` contain elements that are equal but distinguishable (e.g. via `===`), which of these elements is present in the result is unspecified.
## Combining Sets

- [union(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/union(_:))
- [formUnion(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formunion(_:))
- [formIntersection(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formintersection(_:))
- [symmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/symmetricdifference(_:))
- [formSymmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formsymmetricdifference(_:))