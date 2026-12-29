
# load(ordering:)

Atomically loads and returns the current value, applying the specified memory ordering.
```swift
func load(ordering: AtomicLoadOrdering) -> Value
```

## Parameters

The memory ordering to apply on this operation.
## Return Value

The current value.