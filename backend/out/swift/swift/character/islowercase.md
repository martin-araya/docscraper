
# isLowercase

A Boolean value indicating whether this character is considered lowercase.
```swift
var isLowercase: Bool { get }
```

## Discussion

Lowercase characters change when converted to uppercase, but not when converted to lowercase. The following characters are all lowercase:
- “é” (U+0065 LATIN SMALL LETTER E, U+0301 COMBINING ACUTE ACCENT)
- “и” (U+0438 CYRILLIC SMALL LETTER I)
- “π” (U+03C0 GREEK SMALL LETTER PI)

## Checking a Character’s Case

- [isCased](https://docs.swift.org/latest/documentation/swift/character/iscased)
- [isUppercase](https://docs.swift.org/latest/documentation/swift/character/isuppercase)
- [uppercased()](https://docs.swift.org/latest/documentation/swift/character/uppercased())
- [lowercased()](https://docs.swift.org/latest/documentation/swift/character/lowercased())