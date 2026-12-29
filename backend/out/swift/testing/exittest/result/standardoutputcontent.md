
# standardOutputContent

All bytes written to the standard output stream of the exit test before it exited.
```swift
var standardOutputContent: [UInt8]
```

## Discussion

The value of this property may contain any arbitrary sequence of bytes, including sequences that are not valid UTF-8 and cannot be decoded by [String.init(cString:)](https://developer.apple.com/documentation/swift/string/init(cstring:)-6kr8s). Consider using [String.init(validating:as:)](https://developer.apple.com/documentation/swift/string/init(validating:as:)-84qr9) instead.
When checking the value of this property, keep in mind that the standard output stream is globally accessible, and any code running in an exit test may write to it including the operating system and any third-party dependencies you have declared in your package. Rather than comparing the value of this property with [==](https://developer.apple.com/documentation/swift/array/==(_:_:)), use [contains(\_:)](https://developer.apple.com/documentation/swift/collection/contains(_:)) to check if expected output is present.
To enable gathering output from the standard output stream during an exit test, pass `\.standardOutputContent` in the `observedValues` argument of [expect(processExitsWith:observing:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(processexitswith:observing:_:sourcelocation:performing:)) or [require(processExitsWith:observing:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(processexitswith:observing:_:sourcelocation:performing:)).
If you did not request standard output content when running an exit test, the value of this property is the empty array.