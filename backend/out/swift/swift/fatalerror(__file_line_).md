
# fatalError(\_:file:line:)

Unconditionally prints a given message and stops execution.
```swift
func fatalError(_ message: @autoclosure () -> String = String(), file: StaticString = #file, line: UInt = #line) -> Never
```

## Parameters

The string to print. The default is an empty string.
The file name to print with `message`. The default is the file where `fatalError(_:file:line:)` is called.
The line number to print along with `message`. The default is the line number where `fatalError(_:file:line:)` is called.
## Exiting a Program

- [Never](https://docs.swift.org/latest/documentation/swift/never)