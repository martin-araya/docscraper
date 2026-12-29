
# withGroup(resultType:returning:body:)

```swift
static func withGroup<TaskResult, BodyResult>(resultType: TaskResult.Type, returning returnType: BodyResult.Type = BodyResult.self, body: (inout Task.Group<TaskResult>) async throws -> BodyResult) async rethrows -> BodyResult where TaskResult : Sendable
```

## Deprecated

- [Task.Group](https://docs.swift.org/latest/documentation/swift/task/group)
- [Task.Handle](https://docs.swift.org/latest/documentation/swift/task/handle)
- [Task.Priority](https://docs.swift.org/latest/documentation/swift/task/priority)
- [CancellationError()](https://docs.swift.org/latest/documentation/swift/task/cancellationerror())
- [getResult()](https://docs.swift.org/latest/documentation/swift/task/getresult())
- [get()](https://docs.swift.org/latest/documentation/swift/task/get()-4i2gt)
- [get()](https://docs.swift.org/latest/documentation/swift/task/get()-4ohks)
- [sleep(\_:)](https://docs.swift.org/latest/documentation/swift/task/sleep(_:))
- [suspend()](https://docs.swift.org/latest/documentation/swift/task/suspend())
- [runDetached(priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/rundetached(priority:operation:)-88zf5)
- [runDetached(priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/rundetached(priority:operation:)-8s8lh)
- [withCancellationHandler(handler:operation:)](https://docs.swift.org/latest/documentation/swift/task/withcancellationhandler(handler:operation:))
- [withTaskCancellationHandler(handler:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(handler:operation:))
- [withTaskCancellationHandler(handler:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(handler:operation:))