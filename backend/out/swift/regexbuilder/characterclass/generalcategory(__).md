
# generalCategory(\_:)

Returns a character class that matches any element with the given Unicode general category.
```swift
static func generalCategory(_ category: Unicode.GeneralCategory) -> CharacterClass
```

## Discussion

For example, when passed `.uppercaseLetter`, this method is equivalent to `/\p{Uppercase_Letter}/` or `/\p{Lu}/`.