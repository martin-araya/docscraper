
# overlaps(\_:)

Returns a Boolean value indicating whether this range and the given range contain an element in common.
```swift
func overlaps(_ other: Range<Bound>) -> Bool
```

## Parameters

A range to check for elements in common.
## Return Value

`true` if this range and `other` have at least one element in common; otherwise, `false`.
## Discussion

This example shows two overlapping ranges:
```swift
let x: Range = 0...20
print(x.overlaps(10..<1000))
// Prints "true"
```

Because a closed range includes its upper bound, the ranges in the following example overlap:
```swift
let y = 20..<30
print(x.overlaps(y))
// Prints "true"
```

## Comparing Ranges

- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/closedrange/==(_:_:))
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/closedrange/!=(_:_:))
- [overlaps(\_:)](https://docs.swift.org/latest/documentation/swift/closedrange/overlaps(_:)-7dfep)