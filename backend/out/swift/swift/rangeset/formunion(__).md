
# formUnion(\_:)

Adds the contents of the given range set to this range set.
```swift
mutating func formUnion(_ other: RangeSet<Bound>)
```

## Parameters

A range set to merge with this one.
## Discussion

O(*m* + *n*), where *m* and *n* are the number of ranges in this and the other range set.