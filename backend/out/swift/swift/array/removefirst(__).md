
# removeFirst(\_:)

Removes the specified number of elements from the beginning of the collection.
```swift
mutating func removeFirst(_ k: Int)
```

## Parameters

The number of elements to remove from the collection. `k` must be greater than or equal to zero and must not exceed the number of elements in the collection.
## Discussion

```swift
var bugs = ["Aphid", "Bumblebee", "Cicada", "Damselfly", "Earwig"]
bugs.removeFirst(3)
print(bugs)
// Prints "["Damselfly", "Earwig"]"
```

Calling this method may invalidate any existing indices for use with this collection.
O(*n*), where *n* is the length of the collection.
## Removing Elements

- [remove(at:)](https://docs.swift.org/latest/documentation/swift/array/remove(at:))
- [removeFirst()](https://docs.swift.org/latest/documentation/swift/array/removefirst())
- [removeLast()](https://docs.swift.org/latest/documentation/swift/array/removelast())
- [removeLast(\_:)](https://docs.swift.org/latest/documentation/swift/array/removelast(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-8may1)
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-9twou)
- [removeAll(where:)](https://docs.swift.org/latest/documentation/swift/array/removeall(where:)-5k61r)
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/array/removeall(keepingcapacity:))
- [popLast()](https://docs.swift.org/latest/documentation/swift/array/poplast())