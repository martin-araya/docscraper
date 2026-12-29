
# ThrowingTaskGroup.Iterator

A type that provides an iteration interface over the results of tasks added to the group.
```swift
struct Iterator
```

## Overview

The elements returned by this iterator appear in the order that the tasks *completed*, not in the order that those tasks were added to the task group.
This iterator terminates after all tasks have completed successfully, or after any task completes by throwing an error. If a task completes by throwing an error, it doesn’t return any further task results. After iterating over the results of each task, it’s valid to make a new iterator for the task group, which you can use to iterate over the results of new tasks you add to the group. You can also make a new iterator to resume iteration after a child task throws an error. For example:
```swift
group.addTask { 1 }
group.addTask { throw SomeError }
group.addTask { 2 }

do {
    // Assuming the child tasks complete in order, this prints "1"
    // and then throws an error.
    for try await r in group { print(r) }
} catch {
    // Resolve the error.
}

// Assuming the child tasks complete in order, this prints "2".
for try await r in group { print(r) }
```

`ThrowingTaskGroup.next()`
## Conforms To

[AsyncIteratorProtocol](https://docs.swift.org/latest/documentation/swift/asynciteratorprotocol)
## Supporting Types

- [ThrowingTaskGroup.Element](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/element)
- [ThrowingTaskGroup.AsyncIterator](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/asynciterator)