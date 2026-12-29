
# uppercased()

Returns an uppercased version of this character.
```swift
func uppercased() -> String
```

## Discussion

Because case conversion can result in multiple characters, the result of `uppercased()` is a string.
```swift
let chars: [Character] = ["e", "é", "и", "π", "ß", "1"]
for ch in chars {
    print(ch, "-->", ch.uppercased())
}
// Prints:
// e --> E
// é --> É
// и --> И
// π --> Π
// ß --> SS
// 1 --> 1
```

## Checking a Character’s Case

- [isCased](https://docs.swift.org/latest/documentation/swift/character/iscased)
- [isUppercase](https://docs.swift.org/latest/documentation/swift/character/isuppercase)
- [isLowercase](https://docs.swift.org/latest/documentation/swift/character/islowercase)
- [lowercased()](https://docs.swift.org/latest/documentation/swift/character/lowercased())