
# ObjectIdentifier

A unique identifier for a class instance, actor instance, or metatype.
```swift
@frozen struct ObjectIdentifier
```

## Overview

This unique identifier is valid for comparisons only during the lifetime of the instance.
In Swift, only instances of classes, instances of actors, and metatypes have unique identities. There’s no notion of identity for structures, enumerations, functions, or tuples.
## Conforms To

[AtomicOptionalRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicoptionalrepresentable) · [AtomicRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicrepresentable) · [BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Comparable](https://docs.swift.org/latest/documentation/swift/comparable) · [ConvertibleToBytes](https://docs.swift.org/latest/documentation/swift/convertibletobytes) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Querying Runtime Values

- [Mirror](https://docs.swift.org/latest/documentation/swift/mirror)
- [type(of:)](https://docs.swift.org/latest/documentation/swift/type(of:))
- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/==(_:_:)-958in)
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/!=(_:_:)-18co7)