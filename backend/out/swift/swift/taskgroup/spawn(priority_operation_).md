
# spawn(priority:operation:)

```swift
mutating func spawn(priority: TaskPriority? = nil, operation: @Sendable @escaping () async -> ChildTaskResult)
```

## Deprecated

- [add(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/add(priority:operation:))
- [async(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/async(priority:operation:))
- [asyncUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/asyncunlesscancelled(priority:operation:))
- [spawnUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/spawnunlesscancelled(priority:operation:))
- [waitForAll(isolation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/waitforall(isolation:))