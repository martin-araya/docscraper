
# init(grouping:by:)

```swift
init<S>(grouping values: S, by keyForValue: (S.Element) throws -> Key) rethrows where S : Sequence, Self.Value : CxxVector, S.Element == Self.Value.Element
```