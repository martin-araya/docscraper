
# extendLifetime(\_:)

Extends the lifetime of the given instance.
```swift
func extendLifetime<T>(_ x: borrowing T) where T : ~Copyable, T : ~Escapable
```

## Parameters

An instance to preserve until this function returns.
## Reference Counting

- [Unmanaged](https://docs.swift.org/latest/documentation/swift/unmanaged)
- [withExtendedLifetime(\_:\_:)](https://docs.swift.org/latest/documentation/swift/withextendedlifetime(_:_:)-4mmpv)
- [withExtendedLifetime(\_:\_:)](https://docs.swift.org/latest/documentation/swift/withextendedlifetime(_:_:)-59dz3)