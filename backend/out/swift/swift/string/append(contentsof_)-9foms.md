
# append(contentsOf:)

Adds the elements of a sequence or collection to the end of this collection.
```swift
mutating func append<S>(contentsOf newElements: S) where S : Sequence, Self.Element == S.Element
```

## Parameters

The elements to append to the collection.
## Discussion

The collection being appended to allocates any additional necessary storage to hold the new elements.
The following example appends the elements of a `Range<Int>` instance to an array of integers:
```swift
var numbers = [1, 2, 3, 4, 5]
numbers.append(contentsOf: 10...15)
print(numbers)
// Prints "[1, 2, 3, 4, 5, 10, 11, 12, 13, 14, 15]"
```

O(*m*), where *m* is the length of `newElements`.
## Appending Strings and Characters

- [append(\_:)](https://docs.swift.org/latest/documentation/swift/string/append(_:)-4xa8f)
- [append(\_:)](https://docs.swift.org/latest/documentation/swift/string/append(_:)-4xi3j)
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/string/append(contentsof:)-oxek)
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/string/append(contentsof:)-9vb4t)
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/string/append(contentsof:)-7est5)
- [reserveCapacity(\_:)](https://docs.swift.org/latest/documentation/swift/string/reservecapacity(_:))
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:))
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+=(_:_:))
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:)-6h59y)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:)-n329)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:)-9fm57)
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+=(_:_:)-676gx)