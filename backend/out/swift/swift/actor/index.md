
# Actor

Common protocol to which all actors conform.
```swift
protocol Actor : AnyObject, Sendable
```

## Overview

The `Actor` protocol generalizes over all `actor` types. Actor types implicitly conform to this protocol.
### Actors and SerialExecutors

By default, actors execute tasks on a shared global concurrency thread pool. This pool is shared by all default actors and tasks, unless an actor or task specified a more specific executor requirement.
It is possible to configure an actor to use a specific [SerialExecutor](https://docs.swift.org/latest/documentation/swift/serialexecutor), as well as impact the scheduling of default tasks and actors by using a [TaskExecutor](https://docs.swift.org/latest/documentation/swift/taskexecutor).
[SerialExecutor](https://docs.swift.org/latest/documentation/swift/serialexecutor)
[TaskExecutor](https://docs.swift.org/latest/documentation/swift/taskexecutor)
## Inherits From

[Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Conforming Types

[MainActor](https://docs.swift.org/latest/documentation/swift/mainactor)
## Actors

- [Sendable](https://docs.swift.org/latest/documentation/swift/sendable)
- [MainActor](https://docs.swift.org/latest/documentation/swift/mainactor)
- [GlobalActor](https://docs.swift.org/latest/documentation/swift/globalactor)
- [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
- [isolation()](https://docs.swift.org/latest/documentation/swift/isolation())