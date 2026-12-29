
# AsyncThrowingPrefixWhileSequence

An asynchronous sequence, containing the initial, consecutive elements of the base sequence that satisfy the given error-throwing predicate.
```swift
struct AsyncThrowingPrefixWhileSequence<Base> where Base : AsyncSequence
```

## Conforms To

[AsyncSequence](https://docs.swift.org/latest/documentation/swift/asyncsequence) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Selecting Elements

- [prefix(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/prefix(_:))
- [AsyncPrefixSequence](https://docs.swift.org/latest/documentation/swift/asyncprefixsequence)
- [prefix(while:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/prefix(while:)-2xy95)
- [AsyncPrefixWhileSequence](https://docs.swift.org/latest/documentation/swift/asyncprefixwhilesequence)
- [prefix(while:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/prefix(while:)-6yp5n)