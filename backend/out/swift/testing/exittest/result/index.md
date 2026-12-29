
# ExitTest.Result

A type representing the result of an exit test after it has exited and returned control to the calling test function.
```swift
struct Result
```

## Requirements

- [Exit testing](https://docs.swift.org/latest/documentation/testing/exit-testing)

## Overview

Both [expect(processExitsWith:observing:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(processexitswith:observing:_:sourcelocation:performing:)) and [require(processExitsWith:observing:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(processexitswith:observing:_:sourcelocation:performing:)) return instances of this type.