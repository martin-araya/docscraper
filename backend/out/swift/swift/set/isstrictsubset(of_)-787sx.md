
# isStrictSubset(of:)

Returns a Boolean value that indicates whether the set is a strict subset of the given sequence.
```swift
func isStrictSubset<S>(of possibleStrictSuperset: S) -> Bool where Element == S.Element, S : Sequence
```

## Parameters

A sequence of elements. `possibleStrictSuperset` must be finite.
## Return Value

`true` is the set is strict subset of `possibleStrictSuperset`; otherwise, `false`.
## Discussion

Set *A* is a strict subset of another set *B* if every member of *A* is also a member of *B* and *B* contains at least one element that is not a member of *A*.
```swift
let employees = ["Alicia", "Bethany", "Chris", "Diana", "Eric"]
let attendees: Set = ["Alicia", "Bethany", "Diana"]
print(attendees.isStrictSubset(of: employees))
// Prints "true"

// A set is never a strict subset of itself:
print(attendees.isStrictSubset(of: attendees))
// Prints "false"
```

## Comparing Sets

- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/set/==(_:_:))
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/set/!=(_:_:))
- [isSubset(of:)](https://docs.swift.org/latest/documentation/swift/set/issubset(of:)-1d7pp)
- [isSubset(of:)](https://docs.swift.org/latest/documentation/swift/set/issubset(of:)-6qyo5)
- [isStrictSubset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsubset(of:)-96vc3)
- [isSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/issuperset(of:)-9iz62)
- [isSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/issuperset(of:)-90hri)
- [isStrictSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsuperset(of:)-4d27m)
- [isStrictSuperset(of:)](https://docs.swift.org/latest/documentation/swift/set/isstrictsuperset(of:)-58ejg)
- [isDisjoint(with:)](https://docs.swift.org/latest/documentation/swift/set/isdisjoint(with:)-8ngmk)
- [isDisjoint(with:)](https://docs.swift.org/latest/documentation/swift/set/isdisjoint(with:)-2onid)