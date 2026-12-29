
# removeLast()

Removes and returns the last element of the collection.
```swift
@discardableResult mutating func removeLast() -> Element
```

## Return Value

The last element of the collection.
## Discussion

The collection must not be empty.
Calling this method may invalidate all saved indices of this collection. Do not rely on a previously stored index value after altering a collection with any operation that can change its length.
O(1)
## Removing Substrings

- [remove(at:)](https://docs.swift.org/latest/documentation/swift/string/remove(at:))
- [remove(at:)](https://docs.swift.org/latest/documentation/swift/string/remove(at:)-5g0wm)
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/string/removeall(keepingcapacity:))
- [removeAll(where:)](https://docs.swift.org/latest/documentation/swift/string/removeall(where:))
- [removeFirst()](https://docs.swift.org/latest/documentation/swift/string/removefirst())
- [removeFirst(\_:)](https://docs.swift.org/latest/documentation/swift/string/removefirst(_:))
- [removeLast(\_:)](https://docs.swift.org/latest/documentation/swift/string/removelast(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:)-8maxn)
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:)-9twng)
- [drop(while:)](https://docs.swift.org/latest/documentation/swift/string/drop(while:))
- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/string/dropfirst(_:))
- [dropLast(\_:)](https://docs.swift.org/latest/documentation/swift/string/droplast(_:))
- [popLast()](https://docs.swift.org/latest/documentation/swift/string/poplast())