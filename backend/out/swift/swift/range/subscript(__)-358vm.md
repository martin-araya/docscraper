
# subscript(\_:)

Accesses the subsequence bounded by the given range.
```swift
subscript(bounds: Range<Index>) -> Range<Bound> { get }
```

## Parameters

A range of the range’s indices. The upper and lower bounds of the `bounds` range must be valid indices of the collection.