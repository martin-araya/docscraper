
# MutableRef

A safe mutable reference allowing in-place mutation to an exclusive value.
```swift
@frozen struct MutableRef<Value> where Value : ~Copyable
```

## Conforms To

[Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Borrowing

- [Ref](https://docs.swift.org/latest/documentation/swift/ref)