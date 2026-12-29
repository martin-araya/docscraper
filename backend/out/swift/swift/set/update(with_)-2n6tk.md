
# update(with:)

Inserts the given element into the set unconditionally.
```swift
@discardableResult mutating func update(with newMember: Element) -> Element?
```

## Parameters

An element to insert into the set.
## Return Value

An element equal to `newMember` if the set already contained such a member; otherwise, `nil`. In some cases, the returned element may be distinguishable from `newMember` by identity comparison or some other means.
## Discussion

If an element equal to `newMember` is already contained in the set, `newMember` replaces the existing element. In this example, an existing element is inserted into `classDays`, a set of days of the week.
```swift
enum DayOfTheWeek: Int {
    case sunday, monday, tuesday, wednesday, thursday,
        friday, saturday
}

var classDays: Set<DayOfTheWeek> = [.monday, .wednesday, .friday]
print(classDays.update(with: .monday))
// Prints "Optional(DayOfTheWeek.monday)"
```

## Adding Elements

- [insert(\_:)](https://docs.swift.org/latest/documentation/swift/set/insert(_:)-nads)
- [insert(\_:)](https://docs.swift.org/latest/documentation/swift/set/insert(_:)-yar4)
- [update(with:)](https://docs.swift.org/latest/documentation/swift/set/update(with:)-7r2g)
- [reserveCapacity(\_:)](https://docs.swift.org/latest/documentation/swift/set/reservecapacity(_:))