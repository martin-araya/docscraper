
# exchange(\_:ordering:)

Atomically sets the current value to `desired` and returns the original value, applying the specified memory ordering.
```swift
func exchange(_ desired: consuming Value, ordering: AtomicUpdateOrdering) -> Value
```

## Parameters

The desired new value.
The memory ordering to apply on this operation.
## Return Value

The original value.