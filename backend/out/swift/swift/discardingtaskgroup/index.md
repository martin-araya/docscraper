
# DiscardingTaskGroup

A discarding group that contains dynamically created child tasks.
```swift
@frozen struct DiscardingTaskGroup
```

## Overview

To create a discarding task group, call the [withDiscardingTaskGroup(returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withdiscardingtaskgroup(returning:isolation:body:)) method.
Don’t use a task group from outside the task where you created it. In most cases, the Swift type system prevents a task group from escaping like that because adding a child task to a task group is a mutating operation, and mutation operations can’t be performed from a concurrent execution context like a child task.
Refer to [TaskGroup](https://docs.swift.org/latest/documentation/swift/taskgroup) documentation for detailed discussion of semantics shared between all task groups.
### Discarding behavior

A discarding task group eagerly discards and releases its child tasks as soon as they complete. This allows for the efficient releasing of memory used by those tasks, which are not retained for future `next()` calls, as would be the case with a [TaskGroup](https://docs.swift.org/latest/documentation/swift/taskgroup).
### Cancellation behavior

A discarding task group becomes canceled in one of the following ways:
- when [cancelAll()](https://docs.swift.org/latest/documentation/swift/discardingtaskgroup/cancelall()) is invoked on it,
- when the [Task](https://docs.swift.org/latest/documentation/swift/task) running this task group is canceled.

Since a `DiscardingTaskGroup` is a structured concurrency primitive, cancellation is automatically propagated through all of its child-tasks (and their child tasks).
A canceled task group can still keep adding tasks, however they will start being immediately canceled, and may act accordingly to this. To avoid adding new tasks to an already canceled task group, use [addTaskUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/discardingtaskgroup/addtaskunlesscancelled(priority:operation:)) rather than the plain [addTask(priority:operation:)](https://docs.swift.org/latest/documentation/swift/discardingtaskgroup/addtask(priority:operation:)) which adds tasks unconditionally.
For information about the language-level concurrency model that `DiscardingTaskGroup` is part of, see [Concurrency](https://docs.swift.org/swift-book/LanguageGuide/Concurrency.html) in [The Swift Programming Language](https://docs.swift.org/swift-book/).
[TaskGroup](https://docs.swift.org/latest/documentation/swift/taskgroup)
[ThrowingTaskGroup](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup)
[ThrowingDiscardingTaskGroup](https://docs.swift.org/latest/documentation/swift/throwingdiscardingtaskgroup)
## Conforms To

[BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable)
## Tasks

- [Task](https://docs.swift.org/latest/documentation/swift/task)
- [TaskGroup](https://docs.swift.org/latest/documentation/swift/taskgroup)
- [withTaskGroup(of:returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withtaskgroup(of:returning:isolation:body:))
- [ThrowingTaskGroup](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup)
- [withThrowingTaskGroup(of:returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withthrowingtaskgroup(of:returning:isolation:body:))
- [TaskPriority](https://docs.swift.org/latest/documentation/swift/taskpriority)
- [withDiscardingTaskGroup(returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withdiscardingtaskgroup(returning:isolation:body:))
- [ThrowingDiscardingTaskGroup](https://docs.swift.org/latest/documentation/swift/throwingdiscardingtaskgroup)
- [withThrowingDiscardingTaskGroup(returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withthrowingdiscardingtaskgroup(returning:isolation:body:))
- [UnsafeCurrentTask](https://docs.swift.org/latest/documentation/swift/unsafecurrenttask)