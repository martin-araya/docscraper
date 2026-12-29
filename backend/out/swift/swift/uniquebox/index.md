
# UniqueBox

A smart pointer type that uniquely owns an instance of `Value` on the heap.
```swift
@frozen struct UniqueBox<Value> where Value : ~Copyable
```

## Conforms To

[Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Heap Storage

- [UniqueArray](https://docs.swift.org/latest/documentation/swift/uniquearray)