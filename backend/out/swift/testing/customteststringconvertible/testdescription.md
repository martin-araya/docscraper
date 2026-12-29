
# testDescription

A description of this instance to use when presenting it in a test’s output.
```swift
var testDescription: String { get }
```

## Requirements

- [Describing and reflecting values](https://docs.swift.org/latest/documentation/testing/describing-values)

## Discussion

Do not use this property directly. To get the test description of a value, use [init(describingForTest:)](https://docs.swift.org/latest/documentation/testing/swift/string/init(describingfortest:)).