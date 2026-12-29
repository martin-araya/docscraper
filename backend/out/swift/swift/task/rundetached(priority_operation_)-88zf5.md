
# runDetached(priority:operation:)

Deprecated, available only for source compatibility reasons.
```swift
@discardableResult static func runDetached(priority: TaskPriority? = nil, operation: @Sendable @escaping () async throws -> Success) -> Task<Success, Error>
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
- [runDetached(priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/rundetached(priority:operation:)-8s8lh)
- [withCancellationHandler(handler:operation:)](https://docs.swift.org/latest/documentation/swift/task/withcancellationhandler(handler:operation:))
- [withTaskCancellationHandler(handler:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(handler:operation:))
- [withGroup(resultType:returning:body:)](https://docs.swift.org/latest/documentation/swift/task/withgroup(resulttype:returning:body:))
- [withTaskCancellationHandler(handler:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(handler:operation:))