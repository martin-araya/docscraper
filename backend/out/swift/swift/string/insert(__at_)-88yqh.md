
# insert(\_:at:)

Inserts a new element into the collection at the specified position.
```swift
mutating func insert(_ newElement: Element, at i: Index)
```

## Parameters

The new element to insert into the collection.
The position at which to insert the new element. `index` must be a valid index into the collection.
## Discussion

The new element is inserted before the element currently at the specified index. If you pass the collection’s `endIndex` property as the `index` parameter, the new element is appended to the collection.
```swift
var numbers = [1, 2, 3, 4, 5]
numbers.insert(100, at: 3)
numbers.insert(200, at: numbers.endIndex)

print(numbers)
// Prints "[1, 2, 3, 100, 4, 5, 200]"
```

Calling this method may invalidate any existing indices for use with this collection.
O(*n*), where *n* is the length of the collection. If `` i == endIndex ``, this method is equivalent to `append(_:)`.
## Inserting Characters

- [insert(\_:at:)](https://docs.swift.org/latest/documentation/swift/string/insert(_:at:))
- [insert(contentsOf:at:)](https://docs.swift.org/latest/documentation/swift/string/insert(contentsof:at:)-rdu9)
- [insert(contentsOf:at:)](https://docs.swift.org/latest/documentation/swift/string/insert(contentsof:at:))