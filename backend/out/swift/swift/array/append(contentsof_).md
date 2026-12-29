
# append(contentsOf:)

Adds the elements of a sequence to the end of the array.
```swift
mutating func append<S>(contentsOf newElements: S) where Element == S.Element, S : Sequence
```

## Parameters

The elements to append to the array.
## Discussion

Use this method to append the elements of a sequence to the end of this array. This example appends the elements of a `Range<Int>` instance to an array of integers.
```swift
var numbers = [1, 2, 3, 4, 5]
numbers.append(contentsOf: 10...15)
print(numbers)
// Prints "[1, 2, 3, 4, 5, 10, 11, 12, 13, 14, 15]"
```

O(*m*) on average, where *m* is the length of `newElements`, over many calls to `append(contentsOf:)` on the same array.
## Combining Arrays

- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/array/append(contentsof:)-9foli)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+(_:_:)-6h58k)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+(_:_:)-n33n)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+(_:_:))
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+(_:_:)-9fm5l)
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+=(_:_:)-676ib)
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+=(_:_:))