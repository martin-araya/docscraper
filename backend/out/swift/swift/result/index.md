
# Result

A value that represents either a success or a failure, including an associated value in each case.
```swift
@frozen enum Result<Success, Failure> where Failure : Error, Success : ~Copyable, Success : ~Escapable
```

## Requirements

- [Preserving the Results of a Throwing Expression](https://docs.swift.org/latest/documentation/swift/preserving-the-results-of-a-throwing-expression)
- [Writing Failable Asynchronous APIs](https://docs.swift.org/latest/documentation/swift/writing-failable-asynchronous-apis)

## Conforms To

[Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Errors

- [Error](https://docs.swift.org/latest/documentation/swift/error)