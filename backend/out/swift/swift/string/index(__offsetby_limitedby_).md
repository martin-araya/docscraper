
# index(\_:offsetBy:limitedBy:)

Returns an index that is the specified distance from the given index, unless that distance is beyond a given limiting index.
```swift
func index(_ i: Index, offsetBy distance: Int, limitedBy limit: Index) -> Index?
```

## Parameters

A valid index of the collection.
The distance to offset `i`.
A valid index of the collection to use as a limit. If `` distance > 0 ``, a limit that is less than `i` has no effect. Likewise, if `` distance < 0 ``, a limit that is greater than `i` has no effect.
## Return Value

An index offset by `distance` from the index `i`, unless that index would be beyond `limit` in the direction of movement. In that case, the method returns `nil`.
## Discussion

The following example obtains an index advanced four positions from a string’s starting index and then prints the character at that position. The operation doesn’t require going beyond the limiting `s.endIndex` value, so it succeeds.
```swift
let s = "Swift"
if let i = s.index(s.startIndex, offsetBy: 4, limitedBy: s.endIndex) {
    print(s[i])
}
// Prints "t"
```

The next example attempts to retrieve an index six positions from `s.startIndex` but fails, because that distance is beyond the index passed as `limit`.
```swift
let j = s.index(s.startIndex, offsetBy: 6, limitedBy: s.endIndex)
print(j)
// Prints "nil"
```

The value passed as `distance` must not offset `i` beyond the bounds of the collection, unless the index passed as `limit` prevents offsetting beyond those bounds.
O(*n*), where *n* is the absolute value of `distance`.
## Manipulating Indices

- [startIndex](https://docs.swift.org/latest/documentation/swift/string/startindex)
- [endIndex](https://docs.swift.org/latest/documentation/swift/string/endindex)
- [index(after:)](https://docs.swift.org/latest/documentation/swift/string/index(after:))
- [formIndex(after:)](https://docs.swift.org/latest/documentation/swift/string/formindex(after:))
- [index(before:)](https://docs.swift.org/latest/documentation/swift/string/index(before:))
- [formIndex(before:)](https://docs.swift.org/latest/documentation/swift/string/formindex(before:))
- [index(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/string/index(_:offsetby:))
- [formIndex(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/string/formindex(_:offsetby:))
- [formIndex(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/string/formindex(_:offsetby:limitedby:))
- [distance(from:to:)](https://docs.swift.org/latest/documentation/swift/string/distance(from:to:))
- [indices](https://docs.swift.org/latest/documentation/swift/string/indices)