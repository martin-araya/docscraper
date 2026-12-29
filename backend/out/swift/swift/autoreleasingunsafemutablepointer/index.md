
# AutoreleasingUnsafeMutablePointer

A mutable pointer addressing an Objective-C reference that doesn’t own its target.
```swift
@frozen struct AutoreleasingUnsafeMutablePointer<Pointee>
```

## Requirements

- [Using Imported C Functions in Swift](https://docs.swift.org/latest/documentation/swift/using-imported-c-functions-in-swift)

## Overview

`Pointee` must be a class type or `Optional<C>` where `C` is a class.
This type has implicit conversions to allow passing any of the following to a C or ObjC API:
- `nil`, which gets passed as a null pointer,
- an inout argument of the referenced type, which gets passed as a pointer to a writeback temporary with autoreleasing ownership semantics,
- an `UnsafeMutablePointer<Pointee>`, which is passed as-is.

Passing pointers to mutable arrays of ObjC class pointers is not directly supported. Unlike `UnsafeMutablePointer<Pointee>`, `AutoreleasingUnsafeMutablePointer<Pointee>` must reference storage that does not own a reference count to the referenced value. UnsafeMutablePointer’s operations, by contrast, assume that the referenced storage owns values loaded from or stored to it.
This type does not carry an owner pointer unlike the other C\*Pointer types because it only needs to reference the results of inout conversions, which already have writeback-scoped lifetime.
## Conforms To

[BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [CVarArg](https://docs.swift.org/latest/documentation/swift/cvararg) · [Comparable](https://docs.swift.org/latest/documentation/swift/comparable) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible) · [CustomReflectable](https://docs.swift.org/latest/documentation/swift/customreflectable) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [Strideable](https://docs.swift.org/latest/documentation/swift/strideable)
## C Pointers

- [OpaquePointer](https://docs.swift.org/latest/documentation/swift/opaquepointer)