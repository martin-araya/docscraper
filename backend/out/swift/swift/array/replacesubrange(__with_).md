
# replaceSubrange(\_:with:)

Replaces a range of elements with the elements in the specified collection.
```swift
mutating func replaceSubrange<C>(_ subrange: Range<Int>, with newElements: C) where Element == C.Element, C : Collection
```

## Parameters

The subrange of the array to replace. The start and end of a subrange must be valid indices of the array.
The new elements to add to the array.
## Discussion

This method has the effect of removing the specified range of elements from the array and inserting the new elements at the same location. The number of new elements need not match the number of elements being removed.
In this example, three elements in the middle of an array of integers are replaced by the five elements of a `Repeated<Int>` instance.
```swift
 var nums = [10, 20, 30, 40, 50]
 nums.replaceSubrange(1...3, with: repeatElement(1, count: 5))
 print(nums)
 // Prints "[10, 1, 1, 1, 1, 1, 50]"
```

If you pass a zero-length range as the `subrange` parameter, this method inserts the elements of `newElements` at `subrange.startIndex`. Calling the `insert(contentsOf:at:)` method instead is preferred.
Likewise, if you pass a zero-length collection as the `newElements` parameter, this method removes the elements in the given subrange without replacement. Calling the `removeSubrange(_:)` method instead is preferred.
O(*n* + *m*), where *n* is length of the array and *m* is the length of `newElements`. If the call to this method simply appends the contents of `newElements` to the array, this method is equivalent to `append(contentsOf:)`.
## Adding Elements

- [append(\_:)](https://docs.swift.org/latest/documentation/swift/array/append(_:))
- [insert(\_:at:)](https://docs.swift.org/latest/documentation/swift/array/insert(_:at:))
- [insert(contentsOf:at:)](https://docs.swift.org/latest/documentation/swift/array/insert(contentsof:at:))
- [replaceSubrange(\_:with:)](https://docs.swift.org/latest/documentation/swift/array/replacesubrange(_:with:)-7293p)
- [reserveCapacity(\_:)](https://docs.swift.org/latest/documentation/swift/array/reservecapacity(_:))