
# subscript(\_:)

Accesses the byte at the given offset in the memory region as a `UInt8` value.
```swift
subscript(i: Int) -> Element { get nonmutating set }
```

## Parameters

The offset of the byte to access. `i` must be in the range `0..<count`.