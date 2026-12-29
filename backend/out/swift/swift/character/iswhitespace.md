
# isWhitespace

A Boolean value indicating whether this character represents whitespace, including newlines.
```swift
var isWhitespace: Bool { get }
```

## Discussion

For example, the following characters all represent whitespace:
- “\\t” (U+0009 CHARACTER TABULATION)
- “ “ (U+0020 SPACE)
- U+2029 PARAGRAPH SEPARATOR
- U+3000 IDEOGRAPHIC SPACE

## Inspecting a Character

- [isLetter](https://docs.swift.org/latest/documentation/swift/character/isletter)
- [isPunctuation](https://docs.swift.org/latest/documentation/swift/character/ispunctuation)
- [isNewline](https://docs.swift.org/latest/documentation/swift/character/isnewline)
- [isSymbol](https://docs.swift.org/latest/documentation/swift/character/issymbol)
- [isMathSymbol](https://docs.swift.org/latest/documentation/swift/character/ismathsymbol)
- [isCurrencySymbol](https://docs.swift.org/latest/documentation/swift/character/iscurrencysymbol)