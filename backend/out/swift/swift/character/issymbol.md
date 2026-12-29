
# isSymbol

A Boolean value indicating whether this character represents a symbol.
```swift
var isSymbol: Bool { get }
```

## Discussion

This property is `true` only for characters composed of scalars in the “Math\_Symbol”, “Currency\_Symbol”, “Modifier\_Symbol”, or “Other\_Symbol” categories in the [Unicode Standard](https://unicode.org/reports/tr44/#General_Category_Values).
For example, the following characters all represent symbols:
- “®” (U+00AE REGISTERED SIGN)
- “⌹” (U+2339 APL FUNCTIONAL SYMBOL QUAD DIVIDE)
- “⡆” (U+2846 BRAILLE PATTERN DOTS-237)

## Inspecting a Character

- [isLetter](https://docs.swift.org/latest/documentation/swift/character/isletter)
- [isPunctuation](https://docs.swift.org/latest/documentation/swift/character/ispunctuation)
- [isNewline](https://docs.swift.org/latest/documentation/swift/character/isnewline)
- [isWhitespace](https://docs.swift.org/latest/documentation/swift/character/iswhitespace)
- [isMathSymbol](https://docs.swift.org/latest/documentation/swift/character/ismathsymbol)
- [isCurrencySymbol](https://docs.swift.org/latest/documentation/swift/character/iscurrencysymbol)