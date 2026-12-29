
# +(\_:\_:)

Creates a new collection by concatenating the elements of two collections.
```swift
static func + <Other>(lhs: Self, rhs: Other) -> Self where Other : RangeReplaceableCollection, Self.Element == Other.Element
```

## Parameters

A range-replaceable collection.
Another range-replaceable collection.
## Discussion

The two arguments must have the same `Element` type. For example, you can concatenate the elements of two integer arrays.
```swift
let lowerNumbers = [1, 2, 3, 4]
let higherNumbers: ContiguousArray = [5, 6, 7, 8, 9, 10]
let allNumbers = lowerNumbers + higherNumbers
print(allNumbers)
// Prints "[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]"
```

The resulting collection has the type of the argument on the left-hand side. In the example above, `moreNumbers` has the same type as `numbers`, which is `[Int]`.
## Combining Arrays

- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/array/append(contentsof:))
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/array/append(contentsof:)-9foli)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+(_:_:)-6h58k)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+(_:_:)-n33n)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+(_:_:))
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+=(_:_:)-676ib)
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/+=(_:_:))