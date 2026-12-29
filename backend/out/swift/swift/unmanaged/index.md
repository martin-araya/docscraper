
# Unmanaged

A type for propagating an unmanaged object reference.
```swift
@frozen struct Unmanaged<Instance> where Instance : AnyObject
```

## Overview

When you use this type, you become partially responsible for keeping the object alive.
## Conforms To

[AtomicOptionalRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicoptionalrepresentable) · [AtomicRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicrepresentable) · [BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Reference Counting

- [withExtendedLifetime(\_:\_:)](https://docs.swift.org/latest/documentation/swift/withextendedlifetime(_:_:)-4mmpv)
- [withExtendedLifetime(\_:\_:)](https://docs.swift.org/latest/documentation/swift/withextendedlifetime(_:_:)-59dz3)
- [extendLifetime(\_:)](https://docs.swift.org/latest/documentation/swift/extendlifetime(_:))