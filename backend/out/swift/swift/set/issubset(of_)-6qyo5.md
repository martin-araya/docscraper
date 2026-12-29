
# isSubset(of:)

Returns a Boolean value that indicates whether the set is a subset of the given sequence.
```swift
func isSubset<S>(of possibleSuperset: S) -> Bool where Element == S.Element, S : Sequence
```

## Parameters

A sequence of elements. `possibleSuperset` must be finite.
## Return Value

`true` if the set is a subset of `possibleSuperset`; otherwise, `false`.
## Discussion

Set *A* is a subset of another set *B* if every member of *A* is also a member of *B*.
```swift
let employees = ["Alicia", "Bethany", "Chris", "Diana", "Eric"]
let attendees: Set = ["Alicia", "Bethany", "Diana"]
print(attendees.isSubset(of: employees))
// Prints "true"
```

## Comparing Sets

- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/set/==(_:_:))
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/set/!=(_:_:))
- [isSubset(of:)](https://docs.swift.org/latest/documentation/swift/set/issubset(of:)-1d7pp)
- [isStrictSubset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsubset(of:)-96vc3)
- [isStrictSubset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsubset(of:)-787sx)
- [isSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/issuperset(of:)-9iz62)
- [isSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/issuperset(of:)-90hri)
- [isStrictSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsuperset(of:)-4d27m)
- [isStrictSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsuperset(of:)-58ejg)
- [isDisjoint(with:)](https://docs.swift.org/latest/documentation/swift/set/isdisjoint(with:)-8ngmk)
- [isDisjoint(with:)](https://docs.swift.org/latest/documentation/swift/set/isdisjoint(with:)-2onid)