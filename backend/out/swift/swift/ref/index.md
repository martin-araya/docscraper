
# Ref

A safe reference allowing in-place reads to a shared value.
```swift
@frozen struct Ref<Value> where Value : ~Copyable
```

## Conforms To

[BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Borrowing

- [MutableRef](https://docs.swift.org/latest/documentation/swift/mutableref)