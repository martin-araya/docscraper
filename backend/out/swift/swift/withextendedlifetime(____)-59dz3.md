
# withExtendedLifetime(\_:\_:)

Evaluates a closure while ensuring that the given instance is not destroyed before the closure returns.
```swift
func withExtendedLifetime<T, E, Result>(_ x: borrowing T, _ body: (borrowing T) throws(E) -> Result) throws(E) -> Result where E : Error, T : ~Copyable, T : ~Escapable, Result : ~Copyable
```

## Parameters

An instance to preserve until the execution of `body` is completed.
A closure to execute that depends on the lifetime of `x` being extended. If `body` has a return value, that value is also used as the return value for the `withExtendedLifetime(_:_:)` method.
## Return Value

The return value, if any, of the `body` closure parameter.
## Reference Counting

- [Unmanaged](https://docs.swift.org/latest/documentation/swift/unmanaged)
- [withExtendedLifetime(\_:\_:)](https://docs.swift.org/latest/documentation/swift/withextendedlifetime(_:_:)-4mmpv)
- [extendLifetime(\_:)](https://docs.swift.org/latest/documentation/swift/extendlifetime(_:))