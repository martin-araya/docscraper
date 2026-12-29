
# isEmpty

A Boolean value indicating whether the collection is empty.
```swift
var isEmpty: Bool { get }
```

## Discussion

When you need to check whether your collection is empty, use the `isEmpty` property instead of checking that the `count` property is equal to zero. For collections that don’t conform to `RandomAccessCollection`, accessing the `count` property iterates through the elements of the collection.
```swift
let horseName = "Silver"
if horseName.isEmpty {
    print("My horse has no name.")
} else {
    print("Hi ho, \(horseName)!")
}
// Prints "Hi ho, Silver!")
```

O(1)
## Inspecting an Array

- [count](https://docs.swift.org/latest/documentation/swift/array/count)
- [capacity](https://docs.swift.org/latest/documentation/swift/array/capacity)