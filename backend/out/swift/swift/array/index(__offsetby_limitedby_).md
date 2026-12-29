
# index(\_:offsetBy:limitedBy:)

Returns an index that is the specified distance from the given index, unless that distance is beyond a given limiting index.
```swift
func index(_ i: Int, offsetBy distance: Int, limitedBy limit: Int) -> Int?
```

## Parameters

A valid index of the array.
The distance to offset `i`.
A valid index of the collection to use as a limit. If `` distance > 0 ``, `limit` has no effect if it is less than `i`. Likewise, if `` distance < 0 ``, `limit` has no effect if it is greater than `i`.
## Return Value

An index offset by `distance` from the index `i`, unless that index would be beyond `limit` in the direction of movement. In that case, the method returns `nil`.
## Discussion

The following example obtains an index advanced four positions from an array’s starting index and then prints the element at that position. The operation doesn’t require going beyond the limiting `numbers.endIndex` value, so it succeeds.
```swift
let numbers = [10, 20, 30, 40, 50]
if let i = numbers.index(numbers.startIndex,
                         offsetBy: 4,
                         limitedBy: numbers.endIndex) {
    print(numbers[i])
}
// Prints "50"
```

The next example attempts to retrieve an index ten positions from `numbers.startIndex`, but fails, because that distance is beyond the index passed as `limit`.
```swift
let j = numbers.index(numbers.startIndex,
                      offsetBy: 10,
                      limitedBy: numbers.endIndex)
print(j)
// Prints "nil"
```

The value passed as `distance` must not offset `i` beyond the bounds of the collection, unless the index passed as `limit` prevents offsetting beyond those bounds.
O(1)
## Manipulating Indices

- [startIndex](https://docs.swift.org/latest/documentation/swift/array/startindex)
- [endIndex](https://docs.swift.org/latest/documentation/swift/array/endindex)
- [index(after:)](https://docs.swift.org/latest/documentation/swift/array/index(after:))
- [formIndex(after:)](https://docs.swift.org/latest/documentation/swift/array/formindex(after:))
- [index(before:)](https://docs.swift.org/latest/documentation/swift/array/index(before:))
- [formIndex(before:)](https://docs.swift.org/latest/documentation/swift/array/formindex(before:))
- [index(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/array/index(_:offsetby:))
- [formIndex(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/array/formindex(_:offsetby:))
- [formIndex(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/array/formindex(_:offsetby:limitedby:))
- [distance(from:to:)](https://docs.swift.org/latest/documentation/swift/array/distance(from:to:))