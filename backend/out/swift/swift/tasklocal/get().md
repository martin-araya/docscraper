
# get()

Gets the value currently bound to this task-local from the current task.
```swift
@abi(func get_aeic() -> Value) func get() -> Value
```

## Discussion

If no current value binding is available in the context where this call is made, or if the task-local has no value bound, this will return the `defaultValue` of the task local.
A task local value may still be bound and read even without a Swift concurrency task present, as the underlying storage will fallback to using a managed thread-local value when no task is available. From the perspective of task local APIs, the presented semantics remain exactly the same as when a task is present.