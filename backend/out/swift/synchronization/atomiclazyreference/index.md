
# AtomicLazyReference

A lazily initializable atomic strong reference.
```swift
@frozen struct AtomicLazyReference<Instance> where Instance : AnyObject
```

## Overview

These values can be set (initialized) exactly once, but read many times.
## Conforms To

[Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Atomic Values

- [Atomic](https://docs.swift.org/latest/documentation/synchronization/atomic)
- [WordPair](https://docs.swift.org/latest/documentation/synchronization/wordpair)
- [AtomicRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicrepresentable)
- [AtomicOptionalRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicoptionalrepresentable)