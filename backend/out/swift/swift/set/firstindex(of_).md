
# firstIndex(of:)

Returns the index of the given element in the set, or `nil` if the element is not a member of the set.
```swift
func firstIndex(of member: Element) -> Index?
```

## Parameters

An element to search for in the set.
## Return Value

The index of `member` if it exists in the set; otherwise, `nil`.
## Discussion

O(1)
## Finding Elements

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/set/subscript(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/set/contains(where:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/set/allsatisfy(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/set/first(where:))
- [firstIndex(where:)](https://docs.swift.org/latest/documentation/swift/set/firstindex(where:))
- [index(of:)](https://docs.swift.org/latest/documentation/swift/set/index(of:))
- [min()](https://docs.swift.org/latest/documentation/swift/set/min())
- [min(by:)](https://docs.swift.org/latest/documentation/swift/set/min(by:))
- [max()](https://docs.swift.org/latest/documentation/swift/set/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/set/max(by:))