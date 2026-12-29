
# error

The error which was associated with this issue, if any.
```swift
var error: (any Error)? { get }
```

## Discussion

The value of this property is non-`nil` when [kind](https://docs.swift.org/latest/documentation/testing/issue/kind-swift.property) is [Issue.Kind.errorCaught(\_:)](https://docs.swift.org/latest/documentation/testing/issue/kind-swift.enum/errorcaught(_:)).