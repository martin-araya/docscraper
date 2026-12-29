
# formSymmetricDifference(\_:)

Replace this set with the elements contained in this set or the given set, but not both.
```swift
mutating func formSymmetricDifference<S>(_ other: S) where Element == S.Element, S : Sequence
```

## Parameters

A sequence of elements. `other` must be finite.
## Discussion

In the following example, the elements of the `employees` set that are also members of `neighbors` are removed from `employees`, while the elements of `neighbors` that are not members of `employees` are added to `employees`. In particular, the names `"Bethany"` and `"Eric"` are removed from `employees` while the name `"Forlani"` is added.
```swift
var employees: Set = ["Alicia", "Bethany", "Diana", "Eric"]
let neighbors = ["Bethany", "Eric", "Forlani"]
employees.formSymmetricDifference(neighbors)
print(employees)
// Prints "["Diana", "Forlani", "Alicia"]"
```

## Combining Sets

- [union(\_:)](https://docs.swift.org/latest/documentation/swift/set/union(_:))
- [formUnion(\_:)](https://docs.swift.org/latest/documentation/swift/set/formunion(_:))
- [intersection(\_:)](https://docs.swift.org/latest/documentation/swift/set/intersection(_:)-1zh8f)
- [intersection(\_:)](https://docs.swift.org/latest/documentation/swift/set/intersection(_:)-6uts9)
- [formIntersection(\_:)](https://docs.swift.org/latest/documentation/swift/set/formintersection(_:))
- [symmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/set/symmetricdifference(_:))
- [formSymmetricDifference(\_:)](https://docs.swift.org/latest/documentation/swift/set/formsymmetricdifference(_:)-22p0m)
- [subtract(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtract(_:)-8gc48)
- [subtract(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtract(_:)-7cd3y)
- [subtracting(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtracting(_:)-3n4lc)
- [subtracting(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtracting(_:)-2qge3)