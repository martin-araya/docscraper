
# waitForAll(isolation:)

Wait for all of the group’s remaining tasks to complete.
```swift
mutating func waitForAll(isolation: isolated (any Actor)? = #isolation) async
```

## Deprecated

- [add(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/add(priority:operation:))
- [async(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/async(priority:operation:))
- [asyncUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/asyncunlesscancelled(priority:operation:))
- [spawn(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/spawn(priority:operation:))
- [spawnUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/spawnunlesscancelled(priority:operation:))