
# isEmpty

A Boolean value indicating whether the range contains no elements.
```swift
var isEmpty: Bool { get }
```

## Discussion

An empty `Range` instance has equal lower and upper bounds.
```swift
let empty: Range = 10..<10
print(empty.isEmpty)
// Prints "true"
```

## Inspecting a Range

- [lowerBound](https://docs.swift.org/latest/documentation/swift/range/lowerbound)
- [upperBound](https://docs.swift.org/latest/documentation/swift/range/upperbound)