
# initialize(to:)

Initializes this pointer’s memory with a single instance of the given value.
```swift
func initialize(to value: consuming Pointee)
```

## Parameters

The instance to initialize this pointer’s pointee to.
## Discussion

The destination memory must be uninitialized or the pointer’s `Pointee` must be a trivial type. After a call to `initialize(to:)`, the memory referenced by this pointer is initialized. Calling this method is roughly equivalent to calling `initialize(repeating:count:)` with a `count` of 1.