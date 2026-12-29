
# withMutableCharacters(\_:)

Applies the given closure to a mutable view of the string’s characters.
```swift
mutating func withMutableCharacters<R>(_ body: (inout Substring) -> R) -> R
```

## Discussion

Previous versions of Swift provided this view since String itself was not a collection. String is now a collection of characters, so this type is now just an alias for String.