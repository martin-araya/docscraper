
# insert(\_:at:)

Inserts a new character at the specified position.
```swift
mutating func insert(_ newElement: Character, at i: Index)
```

## Parameters

The new character to insert into the string.
A valid index of the string. If `i` is equal to the string’s end index, this methods appends `newElement` to the string.
## Discussion

Calling this method invalidates any existing indices for use with this string.
O(*n*), where *n* is the length of the string.
## Inserting Characters

- [insert(\_:at:)](https://docs.swift.org/latest/documentation/swift/string/insert(_:at:)-88yqh)
- [insert(contentsOf:at:)](https://docs.swift.org/latest/documentation/swift/string/insert(contentsof:at:)-rdu9)
- [insert(contentsOf:at:)](https://docs.swift.org/latest/documentation/swift/string/insert(contentsof:at:))