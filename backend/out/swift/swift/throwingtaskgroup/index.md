
# ThrowingTaskGroup

A group that contains throwing, dynamically created child tasks.
```swift
@frozen struct ThrowingTaskGroup<ChildTaskResult, Failure> where ChildTaskResult : Sendable, Failure : Error
```

## Overview

To create a throwing task group, call the `withThrowingTaskGroup(of:returning:body:)` method.
Don’t use a task group from outside the task where you created it. In most cases, the Swift type system prevents a task group from escaping like that because adding a child task to a task group is a mutating operation, and mutation operations can’t be performed from concurrent execution contexts like a child task.
Refer to [TaskGroup](https://docs.swift.org/latest/documentation/swift/taskgroup) documentation for detailed discussion of semantics shared between all task groups.
### Cancellation behavior

A task group becomes canceled in one of the following ways:
- when [cancelAll()](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/cancelall()) is invoked on it,
- when an error is thrown out of the `` withThrowingTaskGroup(...) { } `` closure,
- when the [Task](https://docs.swift.org/latest/documentation/swift/task) running this task group is canceled.

Since a `ThrowingTaskGroup` is a structured concurrency primitive, cancellation is automatically propagated through all of its child-tasks (and their child tasks).
A canceled task group can still keep adding tasks, however they will start being immediately canceled, and may act accordingly to this. To avoid adding new tasks to an already canceled task group, use [addTaskUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtaskunlesscancelled(priority:operation:)) rather than the plain [addTask(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtask(priority:operation:)) which adds tasks unconditionally.
For information about the language-level concurrency model that `ThrowingTaskGroup` is part of, see [Concurrency](https://docs.swift.org/swift-book/LanguageGuide/Concurrency.html) in [The Swift Programming Language](https://docs.swift.org/swift-book/).
[TaskGroup](https://docs.swift.org/latest/documentation/swift/taskgroup)
[DiscardingTaskGroup](https://docs.swift.org/latest/documentation/swift/discardingtaskgroup)
[ThrowingDiscardingTaskGroup](https://docs.swift.org/latest/documentation/swift/throwingdiscardingtaskgroup)
## Conforms To

[AsyncSequence](https://docs.swift.org/latest/documentation/swift/asyncsequence) · [BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable)
## Tasks

- [Task](https://docs.swift.org/latest/documentation/swift/task)
- [TaskGroup](https://docs.swift.org/latest/documentation/swift/taskgroup)
- [withTaskGroup(of:returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withtaskgroup(of:returning:isolation:body:))
- [withThrowingTaskGroup(of:returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withthrowingtaskgroup(of:returning:isolation:body:))
- [TaskPriority](https://docs.swift.org/latest/documentation/swift/taskpriority)
- [DiscardingTaskGroup](https://docs.swift.org/latest/documentation/swift/discardingtaskgroup)
- [withDiscardingTaskGroup(returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withdiscardingtaskgroup(returning:isolation:body:))
- [ThrowingDiscardingTaskGroup](https://docs.swift.org/latest/documentation/swift/throwingdiscardingtaskgroup)
- [withThrowingDiscardingTaskGroup(returning:isolation:body:)](https://docs.swift.org/latest/documentation/swift/withthrowingdiscardingtaskgroup(returning:isolation:body:))
- [UnsafeCurrentTask](https://docs.swift.org/latest/documentation/swift/unsafecurrenttask)