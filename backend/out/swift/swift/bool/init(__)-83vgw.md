
# init(\_:)

Creates a new Boolean value from the given string.
```swift
init?(_ description: String)
```

## Parameters

A string representation of the Boolean value.
## Discussion

If the `description` value is any string other than `"true"` or `"false"`, the result is `nil`. This initializer is case sensitive.
## Creating a Boolean From Another Value

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/bool/init(_:)-25sp9)
- [init(fromCxx:)](https://docs.swift.org/latest/documentation/swift/bool/init(fromcxx:))