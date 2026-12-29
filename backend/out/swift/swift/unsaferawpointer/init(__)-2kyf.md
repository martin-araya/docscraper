
# init(\_:)

Creates a new raw pointer from an `AutoreleasingUnsafeMutablePointer` instance.
```swift
init?<T>(_ other: AutoreleasingUnsafeMutablePointer<T>?)
```

## Parameters

The pointer to convert. If `other` is `nil`, the result is `nil`.