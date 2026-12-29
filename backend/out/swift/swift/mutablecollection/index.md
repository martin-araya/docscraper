
# MutableCollection

A collection that supports subscript assignment.
```swift
protocol MutableCollection<Element> : Collection where Self.SubSequence : MutableCollection
```

## Overview

Collections that conform to `MutableCollection` gain the ability to change the value of their elements. This example shows how you can modify one of the names in an array of students.
```swift
var students = ["Ben", "Ivy", "Jordell", "Maxime"]
if let i = students.firstIndex(of: "Maxime") {
    students[i] = "Max"
}
print(students)
// Prints "["Ben", "Ivy", "Jordell", "Max"]"
```

In addition to changing the value of an individual element, you can also change the values of a slice of elements in a mutable collection. For example, you can sort *part* of a mutable collection by calling the mutable `sort()` method on a subscripted subsequence. Here’s an example that sorts the first half of an array of integers:
```swift
var numbers = [15, 40, 10, 30, 60, 25, 5, 100]
numbers[0..<4].sort()
print(numbers)
// Prints "[10, 15, 30, 40, 60, 25, 5, 100]"
```

The `MutableCollection` protocol allows changing the values of a collection’s elements but not the length of the collection itself. For operations that require adding or removing elements, see the `RangeReplaceableCollection` protocol instead.
## Conforming to the MutableCollection Protocol

To add conformance to the `MutableCollection` protocol to your own custom collection, upgrade your type’s subscript to support both read and write access.
A value stored into a subscript of a `MutableCollection` instance must subsequently be accessible at that same position. That is, for a mutable collection instance `a`, index `i`, and value `x`, the two sets of assignments in the following code sample must be equivalent:
```swift
a[i] = x
let y = a[i]

// Must be equivalent to:
a[i] = x
let y = x
```

## Inherits From

[Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Inherited By

[CxxMutableRandomAccessCollection](https://docs.swift.org/latest/documentation/cxx/cxxmutablerandomaccesscollection)
## Conforming Types

[Array](https://docs.swift.org/latest/documentation/swift/array) · [ArraySlice](https://docs.swift.org/latest/documentation/swift/arrayslice) · [CollectionOfOne](https://docs.swift.org/latest/documentation/swift/collectionofone) · [ContiguousArray](https://docs.swift.org/latest/documentation/swift/contiguousarray) · [Dictionary.Values](https://docs.swift.org/latest/documentation/swift/dictionary/values-swift.struct) · [EmptyCollection](https://docs.swift.org/latest/documentation/swift/emptycollection) · [Slice](https://docs.swift.org/latest/documentation/swift/slice) · [UnsafeMutableBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablebufferpointer) · [UnsafeMutableRawBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablerawbufferpointer)
## Collection Mutability

- [RangeReplaceableCollection](https://docs.swift.org/latest/documentation/swift/rangereplaceablecollection)