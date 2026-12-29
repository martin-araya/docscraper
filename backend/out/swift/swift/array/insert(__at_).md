
# insert(\_:at:)

Inserts a new element at the specified position.
```swift
mutating func insert(_ newElement: Element, at i: Int)
```

## Parameters

The new element to insert into the array.
The position at which to insert the new element. `index` must be a valid index of the array or equal to its `endIndex` property.
## Discussion

The new element is inserted before the element currently at the specified index. If you pass the array’s `endIndex` property as the `index` parameter, the new element is appended to the array.
```swift
var numbers = [1, 2, 3, 4, 5]
numbers.insert(100, at: 3)
numbers.insert(200, at: numbers.endIndex)

print(numbers)
// Prints "[1, 2, 3, 100, 4, 5, 200]"
```

O(*n*), where *n* is the length of the array. If `` i == endIndex ``, this method is equivalent to `append(_:)`.
## Adding Elements

- [append(\_:)](https://docs.swift.org/latest/documentation/swift/array/append(_:))
- [insert(contentsOf:at:)](https://docs.swift.org/latest/documentation/swift/array/insert(contentsof:at:))
- [replaceSubrange(\_:with:)](https://docs.swift.org/latest/documentation/swift/array/replacesubrange(_:with:))
- [replaceSubrange(\_:with:)](https://docs.swift.org/latest/documentation/swift/array/replacesubrange(_:with:)-7293p)
- [reserveCapacity(\_:)](https://docs.swift.org/latest/documentation/swift/array/reservecapacity(_:))