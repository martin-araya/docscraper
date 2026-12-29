
# contains(\_:)

Returns a Boolean value indicating whether the given closed range is contained within this closed range.
```swift
func contains(_ other: ClosedRange<Bound>) -> Bool
```

## Parameters

A closed range to check for containment within this closed range.
## Return Value

`true` if `other` is wholly contained within this closed range; otherwise, `false`.
## Discussion

The given closed range is contained within this range if its bounds are contained within this closed range.
```swift
let range = 0...10
range.contains(2...5)        // true
range.contains(2...10)       // true
range.contains(2...12)       // false
```

O(1)
## Checking for Containment

- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/closedrange/contains(_:)-9hh5n)
- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/closedrange/contains(_:)-29358)
- [~=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/closedrange/~=(_:_:))