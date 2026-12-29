
# asyncUnlessCancelled(priority:operation:)

```swift
mutating func asyncUnlessCancelled(priority: TaskPriority? = nil, operation: @Sendable @escaping () async -> ChildTaskResult) -> Bool
```

## Deprecated

- [add(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/add(priority:operation:))
- [async(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/async(priority:operation:))
- [spawn(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/spawn(priority:operation:))
- [spawnUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/spawnunlesscancelled(priority:operation:))
- [waitForAll(isolation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/waitforall(isolation:))