
# formIntersection(\_:)

Removes the elements of this set that aren’t also in the given set.
```swift
mutating func formIntersection(_ other: Self)
```

## Parameters

A set of the same type as the current set.
## Discussion

In the following example, the elements of the `employees` set that are not also members of the `neighbors` set are removed. In particular, the names `"Alicia"`, `"Chris"`, and `"Diana"` are removed.
```swift
var employees: Set = ["Alicia", "Bethany", "Chris", "Diana", "Eric"]
let neighbors: Set = ["Bethany", "Eric", "Forlani", "Greta"]
employees.formIntersection(neighbors)
print(employees)
// Prints "["Bethany", "Eric"]"
```

## Combining Sets

- [union(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/union(_:))
- [formUnion(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formunion(_:))
- [intersection(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/intersection(_:))
- [symmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/symmetricdifference(_:))
- [formSymmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/formsymmetricdifference(_:))