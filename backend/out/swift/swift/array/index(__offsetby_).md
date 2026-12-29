
# index(\_:offsetBy:)

Returns an index that is the specified distance from the given index.
```swift
func index(_ i: Int, offsetBy distance: Int) -> Int
```

## Parameters

A valid index of the array.
The distance to offset `i`.
## Return Value

An index offset by `distance` from the index `i`. If `distance` is positive, this is the same value as the result of `distance` calls to `index(after:)`. If `distance` is negative, this is the same value as the result of `abs(distance)` calls to `index(before:)`.
## Discussion

The following example obtains an index advanced four positions from an array’s starting index and then prints the element at that position.
```swift
let numbers = [10, 20, 30, 40, 50]
let i = numbers.index(numbers.startIndex, offsetBy: 4)
print(numbers[i])
// Prints "50"
```

The value passed as `distance` must not offset `i` beyond the bounds of the collection.
## Manipulating Indices

- [startIndex](https://docs.swift.org/latest/documentation/swift/array/startindex)
- [endIndex](https://docs.swift.org/latest/documentation/swift/array/endindex)
- [index(after:)](https://docs.swift.org/latest/documentation/swift/array/index(after:))
- [formIndex(after:)](https://docs.swift.org/latest/documentation/swift/array/formindex(after:))
- [index(before:)](https://docs.swift.org/latest/documentation/swift/array/index(before:))
- [formIndex(before:)](https://docs.swift.org/latest/documentation/swift/array/formindex(before:))
- [formIndex(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/array/formindex(_:offsetby:))
- [index(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/array/index(_:offsetby:limitedby:))
- [formIndex(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/array/formindex(_:offsetby:limitedby:))
- [distance(from:to:)](https://docs.swift.org/latest/documentation/swift/array/distance(from:to:))