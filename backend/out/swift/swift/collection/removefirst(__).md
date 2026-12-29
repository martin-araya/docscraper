
# removeFirst(\_:)

Removes the specified number of elements from the beginning of the collection.
```swift
mutating func removeFirst(_ k: Int)
```

## Parameters

The number of elements to remove. `k` must be greater than or equal to zero, and must be less than or equal to the number of elements in the collection.
## Discussion

O(1) if the collection conforms to `RandomAccessCollection`; otherwise, O(*k*), where *k* is the specified number of elements.
## Selecting and Excluding Elements

- [popFirst()](https://docs.swift.org/latest/documentation/swift/collection/popfirst())
- [removeFirst()](https://docs.swift.org/latest/documentation/swift/collection/removefirst())