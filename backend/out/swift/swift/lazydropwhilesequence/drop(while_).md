
# drop(while:)

Returns a lazy sequence that skips any initial elements that satisfy `predicate`.
```swift
func drop(while predicate: @escaping (Elements.Element) -> Bool) -> LazyDropWhileSequence<Self.Elements>
```

## Parameters

A closure that takes an element of the sequence as its argument and returns `true` if the element should be skipped or `false` otherwise. Once `predicate` returns `false` it will not be called again.