
# Elements

A `Sequence` that can contain the same elements as this one, possibly with a simpler type.
```swift
associatedtype Elements : Sequence = Self where Self.Element == Self.Elements.Element
```

## Discussion

- See also: `elements`