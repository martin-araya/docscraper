
# fromOpaque(\_:)

Unsafely turns an opaque C pointer into an unmanaged class reference.
```swift
static func fromOpaque(_ value: UnsafeRawPointer) -> Unmanaged
```

## Parameters

An opaque C pointer.
## Return Value

An unmanaged class reference to `value`.
## Discussion

This operation does not change reference counts.
```swift
let str: CFString = Unmanaged.fromOpaque(ptr).takeUnretainedValue()
```