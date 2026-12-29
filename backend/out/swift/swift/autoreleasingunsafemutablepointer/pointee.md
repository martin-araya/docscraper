
# pointee

Retrieve or set the `Pointee` instance referenced by `self`.
```swift
var pointee: Pointee { get nonmutating set }
```

## Discussion

`AutoreleasingUnsafeMutablePointer` is assumed to reference a value with `__autoreleasing` ownership semantics, like `` NSFoo ** `` declarations in ARC. Setting the pointee autoreleases the new value before trivially storing it in the referenced memory.
The pointee has been initialized with an instance of type `Pointee`.
## Accessing a Pointer’s Memory

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/autoreleasingunsafemutablepointer/subscript(_:))