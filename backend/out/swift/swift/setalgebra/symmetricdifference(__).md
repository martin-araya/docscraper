
# symmetricDifference(\_:)

Returns a new set with the elements that are either in this set or in the given set, but not in both.
```swift
func symmetricDifference(_ other: Self) -> Self
```

## Parameters

A set of the same type as the current set.
## Return Value

A new set.
## Discussion

In the following example, the `eitherNeighborsOrEmployees` set is made up of the elements of the `employees` and `neighbors` sets that are not in both `employees` *and* `neighbors`. In particular, the names `"Bethany"` and `"Eric"` do not appear in `eitherNeighborsOrEmployees`.
```swift
let employees: Set = ["Alicia", "Bethany", "Diana", "Eric"]
let neighbors: Set = ["Bethany", "Eric", "Forlani"]
let eitherNeighborsOrEmployees = employees.symmetricDifference(neighbors)
print(eitherNeighborsOrEmployees)
// Prints "["Diana", "Forlani", "Alicia"]"
```

## Combining Sets

- [union(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/union(_:))
- [formUnion(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formunion(_:))
- [intersection(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/intersection(_:))
- [formIntersection(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formintersection(_:))
- [formSymmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formsymmetricdifference(_:))