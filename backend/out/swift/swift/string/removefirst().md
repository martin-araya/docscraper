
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
## Removing Substrings

- [remove(at:)](https://docs.swift.org/latest/documentation/swift/string/remove(at:))
- [remove(at:)](https://docs.swift.org/latest/documentation/swift/string/remove(at:)-5g0wm)
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/string/removeall(keepingcapacity:))
- [removeAll(where:)](https://docs.swift.org/latest/documentation/swift/string/removeall(where:))
- [removeFirst(\_:)](https://docs.swift.org/latest/documentation/swift/string/removefirst(_:))
- [removeLast()](https://docs.swift.org/latest/documentation/swift/string/removelast())
- [removeLast(\_:)](https://docs.swift.org/latest/documentation/swift/string/removelast(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:)-8maxn)
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:)-9twng)
- [drop(while:)](https://docs.swift.org/latest/documentation/swift/string/drop(while:))
- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/string/dropfirst(_:))
- [dropLast(\_:)](https://docs.swift.org/latest/documentation/swift/string/droplast(_:))
- [popLast()](https://docs.swift.org/latest/documentation/swift/string/poplast())