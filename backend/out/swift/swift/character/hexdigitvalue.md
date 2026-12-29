
# hexDigitValue

The numeric value this character represents, if it is a hexadecimal digit.
```swift
var hexDigitValue: Int? { get }
```

## Discussion

Hexadecimal digits include 0-9, Latin letters a-f and A-F, and their fullwidth compatibility forms. If the character does not represent a hexadecimal digit, the value of this property is `nil`.
```swift
let chars: [Character] = ["1", "a", "Ｆ", "g"]
for ch in chars {
    print(ch, "-->", ch.hexDigitValue)
}
// Prints:
// 1 --> Optional(1)
// a --> Optional(10)
// Ｆ --> Optional(15)
// g --> nil
```

## Checking a Character’s Numeric Properties

- [isNumber](https://docs.swift.org/latest/documentation/swift/character/isnumber)
- [isWholeNumber](https://docs.swift.org/latest/documentation/swift/character/iswholenumber)
- [wholeNumberValue](https://docs.swift.org/latest/documentation/swift/character/wholenumbervalue)
- [isHexDigit](https://docs.swift.org/latest/documentation/swift/character/ishexdigit)