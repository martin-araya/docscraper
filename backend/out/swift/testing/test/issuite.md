
# isSuite

Whether or not this instance is a test suite containing other tests.
```swift
var isSuite: Bool { get }
```

## Discussion

Instances of [Test](https://docs.swift.org/latest/documentation/testing/test) attached to types rather than functions are test suites. They do not contain any test logic of their own, but they may have traits added to them that also apply to their subtests.
A test suite can be declared using the [Suite(\_:\_:)](https://docs.swift.org/latest/documentation/testing/suite(_:_:)) macro.