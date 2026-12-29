
# max(\_:ordering:)

Perform an atomic maximum operation and return the old and new value, applying the specified memory ordering.
```swift
@discardableResult func max(_ operand: UInt64, ordering: AtomicUpdateOrdering) -> (oldValue: UInt64, newValue: UInt64)
```

## Parameters

An integer value.
The memory ordering to apply on this operation.
## Return Value

A tuple containing the original value before the operation and the new value after the operation.