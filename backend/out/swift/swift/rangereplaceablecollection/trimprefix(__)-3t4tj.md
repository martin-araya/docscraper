
# trimPrefix(\_:)

Removes `prefix` from the start of the collection.
```swift
mutating func trimPrefix<Prefix>(_ prefix: Prefix) where Prefix : Sequence, Self.Element == Prefix.Element
```

## Parameters

The collection to remove from this collection.