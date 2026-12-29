
# unsafeArgv

Access to the raw argv value from C.
```swift
static var unsafeArgv: UnsafeMutablePointer<UnsafeMutablePointer<Int8>?> { get }
```

## Discussion

The value of this property is a `nil`-terminated C array. Including the trailing `nil`, there are [argc](https://docs.swift.org/latest/documentation/swift/commandline/argc) `` + 1 `` elements in the array.
Accessing the argument vector through this pointer is unsafe. Where possible, use [arguments](https://docs.swift.org/latest/documentation/swift/commandline/arguments) instead.
## Accessing Raw Argument Data

- [argc](https://docs.swift.org/latest/documentation/swift/commandline/argc)