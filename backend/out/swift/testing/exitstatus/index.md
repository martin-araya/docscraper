
# ExitStatus

An enumeration describing possible status a process will report on exit.
```swift
enum ExitStatus
```

## Overview

You can convert an instance of this type to an instance of [ExitTest.Condition](https://docs.swift.org/latest/documentation/testing/exittest/condition) using [init(\_:)](https://docs.swift.org/latest/documentation/testing/exittest/condition/init(_:)). That value can then be used to describe the condition under which an exit test is expected to pass or fail by passing it to [expect(processExitsWith:observing:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(processexitswith:observing:_:sourcelocation:performing:)) or [require(processExitsWith:observing:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(processexitswith:observing:_:sourcelocation:performing:)).
## Checking how processes exit

- [Exit testing](https://docs.swift.org/latest/documentation/testing/exit-testing)
- [expect(processExitsWith:observing:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(processexitswith:observing:_:sourcelocation:performing:))
- [require(processExitsWith:observing:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(processexitswith:observing:_:sourcelocation:performing:))
- [ExitTest](https://docs.swift.org/latest/documentation/testing/exittest)