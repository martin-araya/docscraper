
# Issue.Kind.timeLimitExceeded(timeLimitComponents:)

An issue due to a test reaching its time limit and timing out.
```swift
indirect case timeLimitExceeded(timeLimitComponents: (seconds: Int64, attoseconds: Int64))
```

## Parameters

The time limit reached by the test.
## Requirements

- [Limiting the running time of tests](https://docs.swift.org/latest/documentation/testing/limitingexecutiontime)