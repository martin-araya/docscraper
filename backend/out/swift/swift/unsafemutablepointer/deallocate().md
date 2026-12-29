
# deallocate()

Deallocates the memory block previously allocated at this pointer.
```swift
func deallocate()
```

## Discussion

This pointer must be a pointer to the start of a previously allocated memory block. The memory must not be initialized or `Pointee` must be a trivial type.