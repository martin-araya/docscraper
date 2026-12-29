
# getVaList(\_:)

Returns a `CVaListPointer` that is backed by autoreleased storage, built from the given array of arguments.
```swift
func getVaList(_ args: [CVarArg]) -> CVaListPointer
```

## Parameters

An array of arguments to convert to a C `va_list` pointer.
## Return Value

A pointer that can be used with C functions that take a `va_list` argument.
## Requirements

- [Using Imported C Functions in Swift](https://docs.swift.org/latest/documentation/swift/using-imported-c-functions-in-swift)

## Discussion

You should prefer `withVaList(_:_:)` instead of this function. In some uses, such as in a `class` initializer, you may find that the language rules do not allow you to use `withVaList(_:_:)` as intended.
If you need to pass an optional pointer as a `CVarArg` argument, use the `Int(bitPattern:)` initializer to interpret the optional pointer as an `Int` value, which has the same C variadic calling conventions as a pointer on all supported platforms.
## C Variadic Functions

- [withVaList(\_:\_:)](https://docs.swift.org/latest/documentation/swift/withvalist(_:_:))
- [CVaListPointer](https://docs.swift.org/latest/documentation/swift/cvalistpointer)
- [CVarArg](https://docs.swift.org/latest/documentation/swift/cvararg)