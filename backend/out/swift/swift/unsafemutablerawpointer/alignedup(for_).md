
# alignedUp(for:)

Obtain the next pointer properly aligned to store a value of type `T`.
```swift
func alignedUp<T>(for type: T.Type) -> UnsafeMutableRawPointer where T : ~Copyable, T : ~Escapable
```

## Parameters

The type to be stored at the returned address.
## Return Value

A pointer properly aligned to store a value of type `T`.
## Discussion

If `self` is properly aligned for accessing `T`, this function returns `self`.