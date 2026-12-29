
# AsyncPrefixSequence

An asynchronous sequence, up to a specified maximum length, containing the initial elements of a base asynchronous sequence.
```swift
struct AsyncPrefixSequence<Base> where Base : AsyncSequence
```

## Conforms To

[AsyncSequence](https://docs.swift.org/latest/documentation/swift/asyncsequence) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Selecting Elements

- [prefix(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/prefix(_:))
- [prefix(while:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/prefix(while:)-2xy95)
- [AsyncPrefixWhileSequence](https://docs.swift.org/latest/documentation/swift/asyncprefixwhilesequence)
- [prefix(while:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/prefix(while:)-6yp5n)
- [AsyncThrowingPrefixWhileSequence](https://docs.swift.org/latest/documentation/swift/asyncthrowingprefixwhilesequence)