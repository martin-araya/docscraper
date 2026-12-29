
# failure

A condition that matches when a process exits abnormally
```swift
static var failure: `Self` { get }
```

## Requirements

- [Exit testing](https://docs.swift.org/latest/documentation/testing/exit-testing)

## Discussion

This condition matches any exit code other than `EXIT_SUCCESS` or any signal that causes the process to exit.
## Failing exit conditions

- [exitCode(\_:)](https://docs.swift.org/latest/documentation/testing/exittest/condition/exitcode(_:))
- [signal(\_:)](https://docs.swift.org/latest/documentation/testing/exittest/condition/signal(_:))