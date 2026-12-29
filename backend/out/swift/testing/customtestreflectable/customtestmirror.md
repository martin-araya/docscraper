
# customTestMirror

The custom mirror for this instance.
```swift
var customTestMirror: Mirror { get }
```

## Requirements

- [Describing and reflecting values](https://docs.swift.org/latest/documentation/testing/describing-values)

## Discussion

Do not use this property directly. To get the test reflection of a value, use [init(reflectingForTest:)](https://docs.swift.org/latest/documentation/testing/swift/mirror/init(reflectingfortest:)-6nh7d).