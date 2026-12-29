
# unsafeLoad(fromUncheckedByteOffset:as:)

Returns a new instance of the given type, constructed from the raw memory at the specified offset.
```swift
func unsafeLoad<T>(fromUncheckedByteOffset offset: Int, as type: T.Type) -> T
```

## Parameters

The offset from this pointer, in bytes. `offset` must be nonnegative. The default is zero.
The type of the instance to create.
## Return Value

A new instance of type `T`, read from the raw bytes at `offset`. The returned instance is memory-managed and unassociated with the value in the memory referenced by this pointer.
## Discussion

The memory at this pointer plus `offset` must be properly aligned for accessing `T` and initialized to `T` or another type that is layout compatible with `T`.
This is an unsafe operation. This function does not validate the bounds of the memory access, and failure to meet the preconditions above may produce an invalid value of `T`.