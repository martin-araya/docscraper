
# remove(\_:within:)

Removes the range that contains only the specified index from the range set.
```swift
mutating func remove<C>(_ index: Bound, within collection: C) where Bound == C.Index, C : Collection
```

## Parameters

The index to remove from the range set. `index` must be a valid index of `collection` that isn’t the collection’s `endIndex`.
The collection that contains `index`.
## Discussion

O(*n*), where *n* is the number of ranges in the range set.