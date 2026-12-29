
# ExitTest.Condition

The possible conditions under which an exit test will complete.
```swift
struct Condition
```

## Requirements

- [Exit testing](https://docs.swift.org/latest/documentation/testing/exit-testing)

## Overview

Values of this type are used to describe the conditions under which an exit test is expected to pass or fail by passing them to [expect(processExitsWith:observing:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(processexitswith:observing:_:sourcelocation:performing:)) or [require(processExitsWith:observing:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(processexitswith:observing:_:sourcelocation:performing:)).