
# update(with:)

Inserts the given element into the set unconditionally.
```swift
@discardableResult mutating func update(with newMember: Element) -> Element?
```

## Parameters

An element to insert into the set.
## Return Value

For ordinary sets, an element equal to `newMember` if the set already contained such a member; otherwise, `nil`. In some cases, the returned element may be distinguishable from `newMember` by identity comparison or some other means.
For sets where the set type and element type are the same, like `OptionSet` types, this method returns any intersection between the set and `[newMember]`, or `nil` if the intersection is empty.
## Discussion

If an element equal to `newMember` is already contained in the set, `newMember` replaces the existing element. In this example, an existing element is inserted into `classDays`, a set of days of the week.
```swift
enum DayOfTheWeek: Int {
    case sunday, monday, tuesday, wednesday, thursday,
        friday, saturday
}

var classDays: Set<DayOfTheWeek> = [.monday, .wednesday, .friday]
print(classDays.update(with: .monday))
// Prints "Optional(.monday)"
```

## Adding and Removing Elements

- [insert(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/insert(_:))
- [remove(\_:)](https://docs.swift.org/latest/documentation/swift/setalgebra/remove(_:))