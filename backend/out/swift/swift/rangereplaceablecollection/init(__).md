
# init(\_:)

Creates a new instance of a collection containing the elements of a sequence.
```swift
init<S>(_ elements: S) where S : Sequence, Self.Element == S.Element
```

## Parameters

The sequence of elements for the new collection. `elements` must be finite.