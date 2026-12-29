
# isolation()

Produce a reference to the actor to which the enclosing code is isolated, or `nil` if the code is nonisolated.
```swift
@freestanding(expression) macro isolation<T>() -> T
```

## Overview

If the type annotation provided for `#isolation` is not `` (any Actor)? ``, the type must match the enclosing actor type. If no type annotation is provided, the type defaults to `` (any Actor)? ``.
## Actors

- [Sendable](https://docs.swift.org/latest/documentation/swift/sendable)
- [Actor](https://docs.swift.org/latest/documentation/swift/actor)
- [MainActor](https://docs.swift.org/latest/documentation/swift/mainactor)
- [GlobalActor](https://docs.swift.org/latest/documentation/swift/globalactor)
- [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)