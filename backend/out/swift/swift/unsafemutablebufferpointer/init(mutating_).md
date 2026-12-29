
# init(mutating:)

Creates a mutable typed buffer pointer referencing the same memory as the given immutable buffer pointer.
```swift
init(mutating other: UnsafeBufferPointer<Element>)
```

## Parameters

The immutable buffer pointer to convert.