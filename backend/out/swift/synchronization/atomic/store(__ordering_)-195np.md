
# store(\_:ordering:)

Atomically sets the current value to `desired`, applying the specified memory ordering.
```swift
func store(_ desired: consuming Value, ordering: AtomicStoreOrdering)
```

## Parameters

The desired new value.
The memory ordering to apply on this operation.