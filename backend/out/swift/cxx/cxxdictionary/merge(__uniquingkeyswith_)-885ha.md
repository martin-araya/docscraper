
# merge(\_:uniquingKeysWith:)

```swift
mutating func merge<S, E>(_ other: S, uniquingKeysWith combine: (Value, Value) throws(E) -> Value) throws(E) where S : Sequence, E : Error, S.Element == (Self.Key, Self.Value)
```