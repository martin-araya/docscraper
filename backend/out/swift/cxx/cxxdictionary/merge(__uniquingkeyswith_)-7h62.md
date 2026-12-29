
# merge(\_:uniquingKeysWith:)

```swift
mutating func merge<T, E>(_ other: T, uniquingKeysWith combine: (Value, Value) throws(E) -> Value) throws(E) where T : CxxDictionary, E : Error, Self.Key == T.Key, Self.Value == T.Value
```