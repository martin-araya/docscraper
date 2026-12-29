
# WordPair

A pair of two word sized `UInt`s.
```swift
@frozen struct WordPair
```

## Overview

This type’s primary purpose is to be used in double wide atomic operations. On platforms that support it, atomic operations on `WordPair` are done in a single operation for two words. Users can use this type as itself when used on `Atomic`, or it could be used as an intermediate step for custom `AtomicRepresentable` types that are also double wide.
```swift
let atomicPair = Atomic<WordPair>(WordPair(first: 0, second: 0))
atomicPair.store(WordPair(first: someVersion, second: .max), ordering: .relaxed)
```

When used as an intermediate step for custom `AtomicRepresentable` types, it is critical that their `AtomicRepresentation` be equal to `WordPair.AtomicRepresentation`.
```swift
struct GridPoint {
  var x: Int
  var y: Int
}

extension GridPoint: AtomicRepresentable {
  typealias AtomicRepresentation = WordPair.AtomicRepresentation

  ...
}
```

This type only conforms to `AtomicRepresentable` on platforms that support double wide atomics.
## Conforms To

[AtomicRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicrepresentable) · [BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Comparable](https://docs.swift.org/latest/documentation/swift/comparable) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible) · [CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Atomic Values

- [Atomic](https://docs.swift.org/latest/documentation/synchronization/atomic)
- [AtomicLazyReference](https://docs.swift.org/latest/documentation/synchronization/atomiclazyreference)
- [AtomicRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicrepresentable)
- [AtomicOptionalRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicoptionalrepresentable)