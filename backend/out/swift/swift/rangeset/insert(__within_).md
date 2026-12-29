
# insert(\_:within:)

Inserts a range that contains only the specified index into the range set.
```swift
@discardableResult mutating func insert<C>(_ index: Bound, within collection: C) -> Bool where Bound == C.Index, C : Collection
```

## Parameters

The index to insert into the range set. `index` must be a valid index of `collection` that isn’t the collection’s `endIndex`.
The collection that contains `index`.
## Return Value

`true` if the range set was modified, or `false` if the given `index` was already in the range set.
## Discussion

O(*n*), where *n* is the number of ranges in the range set.