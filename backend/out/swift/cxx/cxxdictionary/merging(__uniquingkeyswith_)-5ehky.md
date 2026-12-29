
# merging(\_:uniquingKeysWith:)

```swift
func merging<S, E>(_ other: S, uniquingKeysWith combine: (Value, Value) throws(E) -> Value) throws(E) -> Self where S : Sequence, E : Error, S.Element == (Self.Key, Self.Value)
```