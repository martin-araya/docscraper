
# init(repeating:count:)

Creates a new array containing the specified number of a single, repeated value.
```swift
init(repeating repeatedValue: Element, count: Int)
```

## Parameters

The element to repeat.
The number of times to repeat the value passed in the `repeating` parameter. `count` must be zero or greater.
## Discussion

Here’s an example of creating an array initialized with five strings containing the letter *Z*.
```swift
let fiveZs = Array(repeating: "Z", count: 5)
print(fiveZs)
// Prints "["Z", "Z", "Z", "Z", "Z"]"
```

## Creating an Array

- [init()](https://docs.swift.org/latest/documentation/swift/array/init())
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/array/init(_:)-1ip9h)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/array/init(_:))
- [init(unsafeUninitializedCapacity:initializingWith:)](https://docs.swift.org/latest/documentation/swift/array/init(unsafeuninitializedcapacity:initializingwith:))