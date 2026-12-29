
# compactMapValues(\_:)

```swift
func compactMapValues<R, E>(_ transform: (Value) throws(E) -> R.Value?) throws(E) -> R where R : CxxDictionary, E : Error, Self.Key == R.Key
```