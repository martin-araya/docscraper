
# removeLast(\_:)

Removes the specified number of elements from the end of the collection.
```swift
mutating func removeLast(_ k: Int)
```

## Parameters

The number of elements to remove from the collection. `k` must be greater than or equal to zero and must not exceed the number of elements in the collection.
## Discussion

Attempting to remove more elements than exist in the collection triggers a runtime error.
Calling this method may invalidate all saved indices of this collection. Do not rely on a previously stored index value after altering a collection with any operation that can change its length.
O(*k*), where *k* is the specified number of elements.
## Removing Elements

- [remove(at:)](https://docs.swift.org/latest/documentation/swift/array/remove(at:))
- [removeFirst()](https://docs.swift.org/latest/documentation/swift/array/removefirst())
- [removeFirst(\_:)](https://docs.swift.org/latest/documentation/swift/array/removefirst(_:))
- [removeLast()](https://docs.swift.org/latest/documentation/swift/array/removelast())
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-8may1)
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-9twou)
- [removeAll(where:)](https://docs.swift.org/latest/documentation/swift/array/removeall(where:)-5k61r)
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/array/removeall(keepingcapacity:))
- [popLast()](https://docs.swift.org/latest/documentation/swift/array/poplast())