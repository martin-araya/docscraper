
# AsyncThrowingDropWhileSequence

An asynchronous sequence which omits elements from the base sequence until a given error-throwing closure returns false, after which it passes through all remaining elements.
```swift
struct AsyncThrowingDropWhileSequence<Base> where Base : AsyncSequence
```

## Conforms To

[AsyncSequence](https://docs.swift.org/latest/documentation/swift/asyncsequence) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Excluding Elements

- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/dropfirst(_:))
- [AsyncDropFirstSequence](https://docs.swift.org/latest/documentation/swift/asyncdropfirstsequence)
- [drop(while:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/drop(while:)-9sp3b)
- [AsyncDropWhileSequence](https://docs.swift.org/latest/documentation/swift/asyncdropwhilesequence)
- [drop(while:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/drop(while:)-67kgo)
- [filter(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/filter(_:)-435af)
- [AsyncFilterSequence](https://docs.swift.org/latest/documentation/swift/asyncfiltersequence)
- [filter(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/filter(_:)-2cc0l)
- [AsyncThrowingFilterSequence](https://docs.swift.org/latest/documentation/swift/asyncthrowingfiltersequence)