
# bitwiseXor(\_:ordering:)

Perform an atomic bitwise XOR operation and return the old and new value, applying the specified memory ordering.
```swift
@discardableResult func bitwiseXor(_ operand: UInt16, ordering: AtomicUpdateOrdering) -> (oldValue: UInt16, newValue: UInt16)
```

## Parameters

An integer value.
The memory ordering to apply on this operation.
## Return Value

A tuple containing the original value before the operation and the new value after the operation.