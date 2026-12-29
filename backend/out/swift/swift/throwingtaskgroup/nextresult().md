
# nextResult()

Wait for the next child task to complete, and return a result containing either the value that the child task returned or the error that it threw.
```swift
nonisolated(nonsending) mutating func nextResult() async -> Result<ChildTaskResult, Failure>?
```

## Return Value

A `Result.success` value containing the value that the child task returned, or a `Result.failure` value containing the error that the child task threw.
## Discussion

The values returned by successive calls to this method appear in the order that the tasks *completed*, not in the order that those tasks were added to the task group. For example:
```swift
group.addTask { 1 }
group.addTask { 2 }

guard let result = await group.nextResult() else {
    return  // No task to wait on, which won't happen in this example.
}

switch result {
case .success(let value): print(value)
case .failure(let error): print("Failure: \(error)")
}
// Prints either "2" or "1".
```

If the next child task throws an error and you propagate that error from this method out of the body of a call to the `ThrowingTaskGroup.withThrowingTaskGroup(of:returning:body:)` method, then all remaining child tasks in that group are implicitly canceled.
`next()`
## Accessing Individual Results

- [next()](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/next())
- [next(isolation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/next(isolation:))
- [isEmpty](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/isempty)
- [waitForAll()](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/waitforall())