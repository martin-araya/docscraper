
# isSuperset(of:)

Returns a Boolean value that indicates whether the set is a superset of the given sequence.
```swift
func isSuperset<S>(of possibleSubset: S) -> Bool where Element == S.Element, S : Sequence
```

## Parameters

A sequence of elements. `possibleSubset` must be finite.
## Return Value

`true` if the set is a superset of `possibleSubset`; otherwise, `false`.
## Discussion

Set *A* is a superset of another set *B* if every member of *B* is also a member of *A*.
```swift
let employees: Set = ["Alicia", "Bethany", "Chris", "Diana", "Eric"]
let attendees = ["Alicia", "Bethany", "Diana"]
print(employees.isSuperset(of: attendees))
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
- [isStrictSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsuperset(of:)-4d27m)
- [isStrictSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsuperset(of:)-58ejg)
- [isDisjoint(with:)](https://docs.swift.org/latest/documentation/swift/set/isdisjoint(with:)-8ngmk)
- [isDisjoint(with:)](https://docs.swift.org/latest/documentation/swift/set/isdisjoint(with:)-2onid)