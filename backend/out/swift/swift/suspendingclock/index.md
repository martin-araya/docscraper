
# SuspendingClock

A clock that measures time that always increments but stops incrementing while the system is asleep.
```swift
struct SuspendingClock
```

## Overview

`SuspendingClock` can be considered as a system awake time clock. The frame of reference of the `Instant` may be bound machine boot or some other locally defined reference point. This means that the instants are only comparable on the same machine in the same booted session.
This clock is suitable for high resolution measurements of execution.
## Conforms To

[Clock](https://docs.swift.org/latest/documentation/swift/clock) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Clocks

- [Clock](https://docs.swift.org/latest/documentation/swift/clock)
- [ContinuousClock](https://docs.swift.org/latest/documentation/swift/continuousclock)