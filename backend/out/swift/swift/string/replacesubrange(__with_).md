
# replaceSubrange(\_:with:)

Replaces the text within the specified bounds with the given characters.
```swift
mutating func replaceSubrange<C>(_ subrange: Range<Index>, with newElements: C) where C : Collection, C.Element == Character
```

## Parameters

The range of text to replace. The bounds of the range must be valid indices of the string.
The new characters to add to the string.
## Discussion

Calling this method invalidates any existing indices for use with this string.
O(*m*), where *m* is the combined length of the string and `newElements`. If the call to `replaceSubrange(_:with:)` simply removes text at the end of the string, the complexity is O(*n*), where *n* is equal to `bounds.count`.
## Replacing Substrings

- [replaceSubrange(\_:with:)](https://docs.swift.org/latest/documentation/swift/string/replacesubrange(_:with:)-72947)