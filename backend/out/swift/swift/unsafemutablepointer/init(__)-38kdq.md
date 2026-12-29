
# init(\_:)

Creates a mutable typed pointer referencing the same memory as the given mutable pointer.
```swift
init?(_ other: UnsafeMutablePointer<Pointee>?)
```

## Parameters

The pointer to convert. If `other` is `nil`, the result is `nil`.