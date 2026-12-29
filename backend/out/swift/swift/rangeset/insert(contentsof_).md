
# insert(contentsOf:)

Inserts the given range into the range set.
```swift
mutating func insert(contentsOf range: Range<Bound>)
```

## Parameters

The range to insert into the set.
## Discussion

O(*n*), where *n* is the number of ranges in the range set.