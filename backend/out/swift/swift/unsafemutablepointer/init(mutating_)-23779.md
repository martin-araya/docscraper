
# init(mutating:)

Creates a mutable typed pointer referencing the same memory as the given immutable pointer.
```swift
init?(mutating other: UnsafePointer<Pointee>?)
```

## Parameters

The immutable pointer to convert. If `other` is `nil`, the result is `nil`.