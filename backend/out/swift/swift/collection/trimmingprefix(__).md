
# trimmingPrefix(\_:)

Returns a new collection of the same type by removing `prefix` from the start of the collection.
```swift
func trimmingPrefix<Prefix>(_ prefix: Prefix) -> SubSequence where Prefix : Sequence, Self.Element == Prefix.Element
```

## Parameters

The collection to remove from this collection.
## Return Value

A collection containing the elements of the collection that are not removed by `prefix`.