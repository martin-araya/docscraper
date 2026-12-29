
# init(extendedGraphemeClusterLiteral:)

Creates a character with the specified value.
```swift
init(extendedGraphemeClusterLiteral value: Character)
```

## Discussion

Do not call this initializer directly. It is used by the compiler when you use a string literal to initialize a `Character` instance. For example:
```swift
let oBreve: Character = "o\u{306}"
print(oBreve)
// Prints "ŏ"
```

The assignment to the `oBreve` constant calls this initializer behind the scenes.
## Infrequently Used Functionality

- [init(unicodeScalarLiteral:)](https://docs.swift.org/latest/documentation/swift/character/init(unicodescalarliteral:))