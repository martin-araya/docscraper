
# init(\_:)

Creates a new sequence that wraps and forwards operations to `base`.
```swift
init<S>(_ base: S) where Element == S.Element, S : Sequence
```