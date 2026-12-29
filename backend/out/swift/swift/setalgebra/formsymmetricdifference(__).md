
# formSymmetricDifference(\_:)

Removes the elements of the set that are also in the given set and adds the members of the given set that are not already in the set.
```swift
mutating func formSymmetricDifference(_ other: Self)
```

## Parameters

A set of the same type.
## Discussion

In the following example, the elements of the `employees` set that are also members of `neighbors` are removed from `employees`, while the elements of `neighbors` that are not members of `employees` are added to `employees`. In particular, the names `"Bethany"` and `"Eric"` are removed from `employees` while the name `"Forlani"` is added.
```swift
var employees: Set = ["Alicia", "Bethany", "Diana", "Eric"]
let neighbors: Set = ["Bethany", "Eric", "Forlani"]
employees.formSymmetricDifference(neighbors)
print(employees)
// Prints "["Diana", "Forlani", "Alicia"]"
```

## Combining Sets

- [union(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/union(_:))
- [formUnion(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formunion(_:))
- [intersection(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/intersection(_:))
- [formIntersection(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formintersection(_:))
- [symmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/symmetricdifference(_:))