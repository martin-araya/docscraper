
# replaceSubrange(\_:moving:)

Replaces the specified range of elements by moving the contents of an output span into their place. On return, the span is left empty.
```swift
mutating func replaceSubrange(_ subrange: Range<Int>, moving items: inout OutputSpan<Element>)
```

## Parameters

The subrange of the array to replace. The bounds of the range must be valid indices in the array.
An output span whose contents are to be moved into the array.
## Discussion

This method has the effect of removing the specified range of elements from the array and inserting the new elements starting at the same location. The number of new elements need not match the number of elements being removed.
If the array does not have sufficient capacity to perform the replacement, then this reallocates the array’s storage to extend its capacity, using a geometric growth rate.
If you pass a zero-length range as the `subrange` parameter, this method inserts the elements of `newElements` at `subrange.lowerBound`. Calling the `insert(moving:at:)` method instead is preferred in this case.
Likewise, if you pass a zero-length buffer as the `newElements` parameter, this method removes the elements in the given subrange without replacement. Calling the `removeSubrange(_:)` method instead is preferred in this case.
O(`self.count` + `items.count`)