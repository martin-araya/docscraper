
# init(\_:)

Creates a type-erased collection that wraps the given collection.
```swift
init<C>(_ base: C) where Element == C.Element, C : RandomAccessCollection
```

## Parameters

The collection to wrap.
## Discussion

O(1).