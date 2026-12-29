
# contains(\_:)

Returns a Boolean value indicating whether the collection contains the given sequence.
```swift
func contains<C>(_ other: C) -> Bool where C : Collection, Self.Element == C.Element
```

## Parameters

A sequence to search for within this collection.
## Return Value

`true` if the collection contains the specified sequence, otherwise `false`.