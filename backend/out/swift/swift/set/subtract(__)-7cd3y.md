
# subtract(\_:)

Removes the elements of the given sequence from the set.
```swift
mutating func subtract<S>(_ other: S) where Element == S.Element, S : Sequence
```

## Parameters

A sequence of elements. `other` must be finite.
## Discussion

In the following example, the elements of the `employees` set that are also elements of the `neighbors` array are removed. In particular, the names `"Bethany"` and `"Eric"` are removed from `employees`.
```swift
var employees: Set = ["Alicia", "Bethany", "Chris", "Diana", "Eric"]
let neighbors = ["Bethany", "Eric", "Forlani", "Greta"]
employees.subtract(neighbors)
print(employees)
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
- [subtracting(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtracting(_:)-3n4lc)
- [subtracting(\_:)](https://docs.swift.org/latest/documentation/swift/set/subtracting(_:)-2qge3)