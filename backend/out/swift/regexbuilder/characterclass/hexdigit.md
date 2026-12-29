
# hexDigit

A character class that matches any hexadecimal digit.
```swift
static var hexDigit: CharacterClass { get }
```

## Discussion

`hexDigit` matches the ASCII characters `0` through `9`, and upper- or lowercase `a` through `f`. The corresponding characters in the “Halfwidth and Fullwidth Forms” Unicode block are not matched by this character class.