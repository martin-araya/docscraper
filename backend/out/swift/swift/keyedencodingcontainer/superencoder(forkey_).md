
# superEncoder(forKey:)

Stores a new nested container for the given key and returns a new encoder instance for encoding `super` into that container.
```swift
mutating func superEncoder(forKey key: Key) -> any Encoder
```

## Parameters

The key to encode `super` for.
## Return Value

A new encoder to pass to `super.encode(to:)`.