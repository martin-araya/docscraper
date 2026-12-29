
# init()

Creates a new, empty array.
```swift
init()
```

## Discussion

This is equivalent to initializing with an empty array literal. For example:
```swift
var emptyArray = Array<Int>()
print(emptyArray.isEmpty)
// Prints "true"

emptyArray = []
print(emptyArray.isEmpty)
// Prints "true"
```

## Creating an Array

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/array/init(_:)-1ip9h)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/array/init(_:))
- [init(repeating:count:)](https://docs.swift.org/latest/documentation/swift/array/init(repeating:count:))
- [init(unsafeUninitializedCapacity:initializingWith:)](https://docs.swift.org/latest/documentation/swift/array/init(unsafeuninitializedcapacity:initializingwith:))