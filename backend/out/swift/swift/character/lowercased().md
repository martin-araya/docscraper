
# lowercased()

Returns a lowercased version of this character.
```swift
func lowercased() -> String
```

## Discussion

Because case conversion can result in multiple characters, the result of `lowercased()` is a string.
```swift
let chars: [Character] = ["E", "É", "И", "Π", "1"]
for ch in chars {
    print(ch, "-->", ch.lowercased())
}
// Prints:
// E --> e
// É --> é
// И --> и
// Π --> π
// 1 --> 1
```

## Checking a Character’s Case

- [isCased](https://docs.swift.org/latest/documentation/swift/character/iscased)
- [isUppercase](https://docs.swift.org/latest/documentation/swift/character/isuppercase)
- [uppercased()](https://docs.swift.org/latest/documentation/swift/character/uppercased())
- [isLowercase](https://docs.swift.org/latest/documentation/swift/character/islowercase)