
# init(bitPattern:)

Creates a new value with the bit pattern of the given pointer.
```swift
init<P>(bitPattern pointer: P?) where P : _Pointer
```

## Parameters

The pointer to use as the source for the new integer.
## Discussion

The new value represents the address of the pointer passed as `pointer`. If `pointer` is `nil`, the result is `0`.
## Working with Memory Addresses

- [init(bitPattern:)](https://docs.swift.org/latest/documentation/swift/int/init(bitpattern:)-2o9co)
- [init(bitPattern:)](https://docs.swift.org/latest/documentation/swift/int/init(bitpattern:)-5qm7a)