
# isDisjoint(with:)

Returns a Boolean value that indicates whether the set has no members in common with the given sequence.
```swift
func isDisjoint<S>(with other: S) -> Bool where Element == S.Element, S : Sequence
```

## Parameters

A sequence of elements. `other` must be finite.
## Return Value

`true` if the set has no elements in common with `other`; otherwise, `false`.
## Discussion

In the following example, the `employees` set is disjoint with the elements of the `visitors` array because no name appears in both.
```swift
let employees: Set = ["Alicia", "Bethany", "Chris", "Diana", "Eric"]
let visitors = ["Marcia", "Nathaniel", "Olivia"]
print(employees.isDisjoint(with: visitors))
// Prints "true"
```

## Comparing Sets

- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/set/==(_:_:))
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/set/!=(_:_:))
- [isSubset(of:)](https://docs.swift.org/latest/documentation/swift/set/issubset(of:)-1d7pp)
- [isSubset(of:)](https://docs.swift.org/latest/documentation/swift/set/issubset(of:)-6qyo5)
- [isStrictSubset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsubset(of:)-96vc3)
- [isStrictSubset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsubset(of:)-787sx)
- [isSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/issuperset(of:)-9iz62)
- [isSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/issuperset(of:)-90hri)
- [isStrictSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsuperset(of:)-4d27m)
- [isStrictSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsuperset(of:)-58ejg)
- [isDisjoint(with:)](https://docs.swift.org/latest/documentation/swift/set/isdisjoint(with:)-8ngmk)