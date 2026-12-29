
# CVarArg

A type whose instances can be encoded, and appropriately passed, as elements of a C `va_list`.
```swift
protocol CVarArg
```

## Requirements

- [Using Imported C Functions in Swift](https://docs.swift.org/latest/documentation/swift/using-imported-c-functions-in-swift)

## Overview

You use this protocol to present a native Swift interface to a C “varargs” API. For example, a program can import a C API like the one defined here:
```c
int c_api(int, va_list arguments)
```

To create a wrapper for the `c_api` function, write a function that takes `CVarArg` arguments, and then call the imported C function using the `withVaList(_:_:)` function:
```swift
func swiftAPI(_ x: Int, arguments: CVarArg...) -> Int {
    return withVaList(arguments) { c_api(x, $0) }
}
```

Swift only imports C variadic functions that use a `va_list` for their arguments. C functions that use the `...` syntax for variadic arguments are not imported, and therefore can’t be called using `CVarArg` arguments.
If you need to pass an optional pointer as a `CVarArg` argument, use the `Int(bitPattern:)` initializer to interpret the optional pointer as an `Int` value, which has the same C variadic calling conventions as a pointer on all supported platforms.
Declaring conformance to the `CVarArg` protocol for types defined outside the standard library is not supported.
## Conforming Types

[AutoreleasingUnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/autoreleasingunsafemutablepointer) · [Bool](https://docs.swift.org/latest/documentation/swift/bool) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8) · [OpaquePointer](https://docs.swift.org/latest/documentation/swift/opaquepointer) · [UInt](https://docs.swift.org/latest/documentation/swift/uint) · [UInt16](https://docs.swift.org/latest/documentation/swift/uint16) · [UInt32](https://docs.swift.org/latest/documentation/swift/uint32) · [UInt64](https://docs.swift.org/latest/documentation/swift/uint64) · [UInt8](https://docs.swift.org/latest/documentation/swift/uint8) · [UnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/unsafemutablepointer) · [UnsafePointer](https://docs.swift.org/latest/documentation/swift/unsafepointer)
## C Variadic Functions

- [withVaList(\_:\_:)](https://docs.swift.org/latest/documentation/swift/withvalist(_:_:))
- [CVaListPointer](https://docs.swift.org/latest/documentation/swift/cvalistpointer)
- [getVaList(\_:)](https://docs.swift.org/latest/documentation/swift/getvalist(_:))