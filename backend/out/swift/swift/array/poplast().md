
# popLast()

Removes and returns the last element of the collection.
```swift
mutating func popLast() -> Element?
```

## Return Value

The last element of the collection if the collection is not empty; otherwise, `nil`.
## Discussion

Calling this method may invalidate all saved indices of this collection. Do not rely on a previously stored index value after altering a collection with any operation that can change its length.
O(1)
## Removing Elements

- [remove(at:)](https://docs.swift.org/latest/documentation/swift/array/remove(at:))
- [removeFirst()](https://docs.swift.org/latest/documentation/swift/array/removefirst())
- [removeFirst(\_:)](https://docs.swift.org/latest/documentation/swift/array/removefirst(_:))
- [removeLast()](https://docs.swift.org/latest/documentation/swift/array/removelast())
- [removeLast(\_:)](https://docs.swift.org/latest/documentation/swift/array/removelast(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-8may1)
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-9twou)
- [removeAll(where:)](https://docs.swift.org/latest/documentation/swift/array/removeall(where:)-5k61r)
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/array/removeall(keepingcapacity:))