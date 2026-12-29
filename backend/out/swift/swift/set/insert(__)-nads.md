
# insert(\_:)

Inserts the given element in the set if it is not already present.
```swift
@discardableResult mutating func insert(_ newMember: Element) -> (inserted: Bool, memberAfterInsert: Element)
```

## Parameters

An element to insert into the set.
## Return Value

`` (true, newMember) `` if `newMember` was not contained in the set. If an element equal to `newMember` was already contained in the set, the method returns `` (false, oldMember) ``, where `oldMember` is the element that was equal to `newMember`. In some cases, `oldMember` may be distinguishable from `newMember` by identity comparison or some other means.
## Discussion

If an element equal to `newMember` is already contained in the set, this method has no effect. In the following example, a new element is inserted into `classDays`, a set of days of the week. When an existing element is inserted, the `classDays` set does not change.
```swift
enum DayOfTheWeek: Int {
    case sunday, monday, tuesday, wednesday, thursday,
        friday, saturday
}

var classDays: Set<DayOfTheWeek> = [.wednesday, .friday]
print(classDays.insert(.monday))
// Prints "(inserted: true, memberAfterInsert: DayOfTheWeek.monday)"
print(classDays)
// Prints "[DayOfTheWeek.friday, DayOfTheWeek.wednesday, DayOfTheWeek.monday]"

print(classDays.insert(.friday))
// Prints "(inserted: false, memberAfterInsert: DayOfTheWeek.friday)"
print(classDays)
// Prints "[DayOfTheWeek.friday, DayOfTheWeek.wednesday, DayOfTheWeek.monday]"
```

## Adding Elements

- [insert(\_:)](https://docs.swift.org/latest/documentation/swift/set/insert(_:)-yar4)
- [update(with:)](https://docs.swift.org/latest/documentation/swift/set/update(with:)-2n6tk)
- [update(with:)](https://docs.swift.org/latest/documentation/swift/set/update(with:)-7r2g)
- [reserveCapacity(\_:)](https://docs.swift.org/latest/documentation/swift/set/reservecapacity(_:))