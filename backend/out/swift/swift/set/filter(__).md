
# filter(\_:)

Returns a new set containing the elements of the set that satisfy the given predicate.
```swift
consuming func filter<E>(_ isIncluded: (Element) throws(E) -> Bool) throws(E) -> Set where E : Error
```

## Parameters

A closure that takes an element as its argument and returns a Boolean value indicating whether the element should be included in the returned set.
## Return Value

A set of the elements that `isIncluded` allows.
## Discussion

In this example, `filter(_:)` is used to include only names shorter than five characters.
```swift
let cast: Set = ["Vivien", "Marlon", "Kim", "Karl"]
let shortNames = cast.filter { $0.count < 5 }

shortNames.isSubset(of: cast)
// true
shortNames.contains("Vivien")
// false
```

## Removing Elements

- [remove(\_:)](https://docs.swift.org/latest/documentation/swift/set/remove(_:)-8p2tv)
- [remove(\_:)](https://docs.swift.org/latest/documentation/swift/set/remove(_:)-4d3i1)
- [removeFirst()](https://docs.swift.org/latest/documentation/swift/set/removefirst())
- [remove(at:)](https://docs.swift.org/latest/documentation/swift/set/remove(at:))
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/set/removeall(keepingcapacity:))