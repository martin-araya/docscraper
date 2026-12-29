
# index(\_:offsetBy:)

Returns an index that is the specified distance from the given index.
```swift
func index(_ i: Index, offsetBy distance: Int) -> Index
```

## Parameters

A valid index of the collection.
The distance to offset `i`.
## Return Value

An index offset by `distance` from the index `i`. If `distance` is positive, this is the same value as the result of `distance` calls to `index(after:)`. If `distance` is negative, this is the same value as the result of `abs(distance)` calls to `index(before:)`.
## Discussion

The following example obtains an index advanced four positions from a string’s starting index and then prints the character at that position.
```swift
let s = "Swift"
let i = s.index(s.startIndex, offsetBy: 4)
print(s[i])
// Prints "t"
```

The value passed as `distance` must not offset `i` beyond the bounds of the collection.
O(*n*), where *n* is the absolute value of `distance`.
## Manipulating Indices

- [startIndex](https://docs.swift.org/latest/documentation/swift/string/startindex)
- [endIndex](https://docs.swift.org/latest/documentation/swift/string/endindex)
- [index(after:)](https://docs.swift.org/latest/documentation/swift/string/index(after:))
- [formIndex(after:)](https://docs.swift.org/latest/documentation/swift/string/formindex(after:))
- [index(before:)](https://docs.swift.org/latest/documentation/swift/string/index(before:))
- [formIndex(before:)](https://docs.swift.org/latest/documentation/swift/string/formindex(before:))
- [index(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/string/index(_:offsetby:limitedby:))
- [formIndex(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/string/formindex(_:offsetby:))
- [formIndex(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/string/formindex(_:offsetby:limitedby:))
- [distance(from:to:)](https://docs.swift.org/latest/documentation/swift/string/distance(from:to:))
- [indices](https://docs.swift.org/latest/documentation/swift/string/indices)