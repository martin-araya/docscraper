
# init(\_:)

Convert this [JobPriority](https://docs.swift.org/latest/documentation/swift/jobpriority) to a [TaskPriority](https://docs.swift.org/latest/documentation/swift/taskpriority).
```swift
init?(_ p: JobPriority)
```

## Discussion

Most values are directly interchangeable, but this initializer reserves the right to fail for certain values.