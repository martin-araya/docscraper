
# ContinuousClock

A clock that measures time that always increments and does not stop incrementing while the system is asleep.
```swift
struct ContinuousClock
```

## Overview

`ContinuousClock` can be considered as a stopwatch style time. The frame of reference of the `Instant` may be bound to process launch, machine boot or some other locally defined reference point. This means that the instants are only comparable locally during the execution of a program.
This clock is suitable for high resolution measurements of execution.
## Conforms To

[Clock](https://docs.swift.org/latest/documentation/swift/clock) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Clocks

- [Clock](https://docs.swift.org/latest/documentation/swift/clock)
- [SuspendingClock](https://docs.swift.org/latest/documentation/swift/suspendingclock)