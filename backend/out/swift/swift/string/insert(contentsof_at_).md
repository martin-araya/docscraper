
# insert(contentsOf:at:)

Inserts a collection of characters at the specified position.
```swift
mutating func insert<S>(contentsOf newElements: S, at i: Index) where S : Collection, S.Element == Character
```

## Parameters

A collection of `Character` elements to insert into the string.
A valid index of the string. If `i` is equal to the string’s end index, this methods appends the contents of `newElements` to the string.
## Discussion

Calling this method invalidates any existing indices for use with this string.
O(*n*), where *n* is the combined length of the string and `newElements`.
## Inserting Characters

- [insert(\_:at:)](https://docs.swift.org/latest/documentation/swift/string/insert(_:at:))
- [insert(\_:at:)](https://docs.swift.org/latest/documentation/swift/string/insert(_:at:)-88yqh)
- [insert(contentsOf:at:)](https://docs.swift.org/latest/documentation/swift/string/insert(contentsof:at:)-rdu9)