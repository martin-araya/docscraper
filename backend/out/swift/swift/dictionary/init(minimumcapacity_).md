
# init(minimumCapacity:)

Creates an empty dictionary with preallocated space for at least the specified number of elements.
```swift
init(minimumCapacity: Int)
```

## Parameters

The minimum number of key-value pairs that the newly created dictionary should be able to store without reallocating its storage buffer.
## Discussion

Use this initializer to avoid intermediate reallocations of a dictionary’s storage buffer when you know how many key-value pairs you are adding to a dictionary after creation.
## Creating a Dictionary

- [init()](https://docs.swift.org/latest/documentation/swift/dictionary/init())
- [init(uniqueKeysWithValues:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(uniquekeyswithvalues:))
- [init(\_:uniquingKeysWith:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(_:uniquingkeyswith:))
- [init(grouping:by:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(grouping:by:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(_:))