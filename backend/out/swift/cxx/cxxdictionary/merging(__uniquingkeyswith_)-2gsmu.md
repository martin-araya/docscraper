
# merging(\_:uniquingKeysWith:)

```swift
func merging<T, E>(_ other: T, uniquingKeysWith combine: (Value, Value) throws(E) -> Value) throws(E) -> Self where T : CxxDictionary, E : Error, Self.Key == T.Key, Self.Value == T.Value
```