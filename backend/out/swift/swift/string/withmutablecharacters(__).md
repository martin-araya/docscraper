
# withMutableCharacters(\_:)

Applies the given closure to a mutable view of the string’s characters.
```swift
mutating func withMutableCharacters<R>(_ body: (inout String) -> R) -> R
```

## Discussion

Previous versions of Swift provided this view since String itself was not a collection. String is now a collection of characters, so this type is now just an alias for String.
## Transforming a String’s Characters

- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/string/compactmap(_:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/string/flatmap(_:)-i3m9)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/string/flatmap(_:)-6chuq)
- [reduce(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/reduce(_:_:))
- [reduce(into:\_:)](https://docs.swift.org/latest/documentation/swift/string/reduce(into:_:))
- [lazy](https://docs.swift.org/latest/documentation/swift/string/lazy)