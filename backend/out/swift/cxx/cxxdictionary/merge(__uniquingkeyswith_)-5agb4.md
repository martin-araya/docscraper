
# merge(\_:uniquingKeysWith:)

```swift
mutating func merge<E>(_ other: Dictionary<Key, Value>, uniquingKeysWith combine: (Value, Value) throws(E) -> Value) throws(E) where E : Error, Self.Key : Hashable
```