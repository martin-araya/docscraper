
# bitwiseAnd(\_:ordering:)

Perform an atomic bitwise AND operation and return the old and new value, applying the specified memory ordering.
```swift
@discardableResult func bitwiseAnd(_ operand: Int32, ordering: AtomicUpdateOrdering) -> (oldValue: Int32, newValue: Int32)
```

## Parameters

An integer value.
The memory ordering to apply on this operation.
## Return Value

A tuple containing the original value before the operation and the new value after the operation.