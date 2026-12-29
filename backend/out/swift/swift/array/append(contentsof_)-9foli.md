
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
## Combining Arrays

- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/array/append(contentsof:))
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+(_:_:)-6h58k)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+(_:_:)-n33n)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+(_:_:))
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+(_:_:)-9fm5l)
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+=(_:_:)-676ib)
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+=(_:_:))