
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
## Removing Substrings

- [remove(at:)](https://docs.swift.org/latest/documentation/swift/string/remove(at:))
- [remove(at:)](https://docs.swift.org/latest/documentation/swift/string/remove(at:)-5g0wm)
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/string/removeall(keepingcapacity:))
- [removeAll(where:)](https://docs.swift.org/latest/documentation/swift/string/removeall(where:))
- [removeFirst()](https://docs.swift.org/latest/documentation/swift/string/removefirst())
- [removeFirst(\_:)](https://docs.swift.org/latest/documentation/swift/string/removefirst(_:))
- [removeLast()](https://docs.swift.org/latest/documentation/swift/string/removelast())
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:)-8maxn)
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:)-9twng)
- [drop(while:)](https://docs.swift.org/latest/documentation/swift/string/drop(while:))
- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/string/dropfirst(_:))
- [dropLast(\_:)](https://docs.swift.org/latest/documentation/swift/string/droplast(_:))
- [popLast()](https://docs.swift.org/latest/documentation/swift/string/poplast())