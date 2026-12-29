
# pointer(to:)

Obtain a mutable pointer to the stored property referred to by a key path.
```swift
func pointer<Property>(to property: WritableKeyPath<Pointee, Property>) -> UnsafeMutablePointer<Property>?
```

## Parameters

A `WritableKeyPath` whose `Root` is `Pointee`.
## Return Value

A mutable pointer to the stored property represented by the key path, or `nil`.
## Discussion

If the key path represents a computed property, this function will return `nil`.