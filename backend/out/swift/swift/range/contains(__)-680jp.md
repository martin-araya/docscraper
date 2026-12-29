
# contains(\_:)

Returns a Boolean value indicating whether the given closed range is contained within this range.
```swift
func contains(_ other: ClosedRange<Bound>) -> Bool
```

## Parameters

A closed range to check for containment within this range.
## Return Value

`true` if `other` is wholly contained within this range; otherwise, `false`.
## Discussion

The given closed range is contained within this range if its bounds are contained within this range. If this range is empty, it cannot contain a closed range, since closed ranges by definition contain their boundaries.
```swift
let range = 0..<10
range.contains(2...5)        // true
range.contains(2...10)       // false
range.contains(2...12)       // false

let emptyRange = 3..<3
emptyRange.contains(3...3)   // false
```

O(1)
## Checking for Containment

- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/range/contains(_:)-76nb4)
- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/range/contains(_:)-4xxju)
- [~=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/range/~=(_:_:))