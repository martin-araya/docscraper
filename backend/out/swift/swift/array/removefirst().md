
# removeFirst()

Removes and returns the first element of the collection.
```swift
@discardableResult mutating func removeFirst() -> Element
```

## Return Value

The removed element.
## Discussion

The collection must not be empty.
```swift
var bugs = ["Aphid", "Bumblebee", "Cicada", "Damselfly", "Earwig"]
bugs.removeFirst()
print(bugs)
// Prints "["Bumblebee", "Cicada", "Damselfly", "Earwig"]"
```

Calling this method may invalidate any existing indices for use with this collection.
O(*n*), where *n* is the length of the collection.
## Removing Elements

- [remove(at:)](https://docs.swift.org/latest/documentation/swift/array/remove(at:))
- [removeFirst(\_:)](https://docs.swift.org/latest/documentation/swift/array/removefirst(_:))
- [removeLast()](https://docs.swift.org/latest/documentation/swift/array/removelast())
- [removeLast(\_:)](https://docs.swift.org/latest/documentation/swift/array/removelast(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-8may1)
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-9twou)
- [removeAll(where:)](https://docs.swift.org/latest/documentation/swift/array/removeall(where:)-5k61r)
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/array/removeall(keepingcapacity:))
- [popLast()](https://docs.swift.org/latest/documentation/swift/array/poplast())