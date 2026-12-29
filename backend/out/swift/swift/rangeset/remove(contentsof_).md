
# remove(contentsOf:)

Removes the given range from the range set.
```swift
mutating func remove(contentsOf range: Range<Bound>)
```

## Parameters

The range to remove from the set.
## Discussion

O(*n*), where *n* is the number of ranges in the range set.