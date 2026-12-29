
# ThrowingDiscardingTaskGroup

A throwing discarding group that contains dynamically created child tasks.
```swift
@frozen struct ThrowingDiscardingTaskGroup<Failure> where Failure : Error
```

## Overview

To create a discarding task group, call the [withDiscardingTaskGroup(returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withdiscardingtaskgroup(returning:isolation:body:)) method.
Don’t use a task group from outside the task where you created it. In most cases, the Swift type system prevents a task group from escaping like that because adding a child task to a task group is a mutating operation, and mutation operations can’t be performed from a concurrent execution context like a child task.
Refer to [TaskGroup](https://docs.swift.org/latest/documentation/swift/taskgroup) documentation for detailed discussion of semantics shared between all task groups.
### Discarding behavior

A discarding task group eagerly discards and releases its child tasks as soon as they complete. This allows for the efficient releasing of memory used by those tasks, which are not retained for future `next()` calls, as would be the case with a [TaskGroup](https://docs.swift.org/latest/documentation/swift/taskgroup).
### Cancellation behavior

A throwing discarding task group becomes canceled in one of the following ways:
- when [cancelAll()](https://docs.swift.org/latest/documentation/swift/throwingdiscardingtaskgroup/cancelall()) is invoked on it,
- when an error is thrown out of the `` withThrowingDiscardingTaskGroup { ... } `` closure,
- when the [Task](https://docs.swift.org/latest/documentation/swift/task) running this task group is canceled.

But also, and uniquely in *discarding* task groups:
- when *any* of its child tasks throws.

The group becoming canceled automatically, and cancelling all of its child tasks, whenever *any* child task throws an error is a behavior unique to discarding task groups, because achieving such semantics is not possible otherwise, due to the missing `next()` method on discarding groups. Accumulating task groups can implement this by manually polling `next()` and deciding to `cancelAll()` when they decide an error should cause the group to become canceled, however a discarding group cannot poll child tasks for results and therefore assumes that child task throws are an indication of a group wide failure. In order to avoid such behavior, use a [DiscardingTaskGroup](https://docs.swift.org/latest/documentation/swift/discardingtaskgroup) instead of a throwing one, or catch specific errors in operations submitted using `addTask`.
Since a `ThrowingDiscardingTaskGroup` is a structured concurrency primitive, cancellation is automatically propagated through all of its child-tasks (and their child tasks).
A canceled task group can still keep adding tasks, however they will start being immediately canceled, and may act accordingly to this. To avoid adding new tasks to an already canceled task group, use [addTaskUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingdiscardingtaskgroup/addtaskunlesscancelled(priority:operation:)) rather than the plain [addTask(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingdiscardingtaskgroup/addtask(priority:operation:)) which adds tasks unconditionally.
For information about the language-level concurrency model that `DiscardingTaskGroup` is part of, see [Concurrency](https://docs.swift.org/swift-book/LanguageGuide/Concurrency.html) in [The Swift Programming Language](https://docs.swift.org/swift-book/).
[TaskGroup](https://docs.swift.org/latest/documentation/swift/taskgroup)
[ThrowingTaskGroup](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup)
[DiscardingTaskGroup](https://docs.swift.org/latest/documentation/swift/discardingtaskgroup)
## Conforms To

[BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable)
## Tasks

- [Task](https://docs.swift.org/latest/documentation/swift/task)
- [TaskGroup](https://docs.swift.org/latest/documentation/swift/taskgroup)
- [withTaskGroup(of:returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withtaskgroup(of:returning:isolation:body:))
- [ThrowingTaskGroup](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup)
- [withThrowingTaskGroup(of:returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withthrowingtaskgroup(of:returning:isolation:body:))
- [TaskPriority](https://docs.swift.org/latest/documentation/swift/taskpriority)
- [DiscardingTaskGroup](https://docs.swift.org/latest/documentation/swift/discardingtaskgroup)
- [withDiscardingTaskGroup(returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withdiscardingtaskgroup(returning:isolation:body:))
- [withThrowingDiscardingTaskGroup(returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withthrowingdiscardingtaskgroup(returning:isolation:body:))
- [UnsafeCurrentTask](https://docs.swift.org/latest/documentation/swift/unsafecurrenttask)