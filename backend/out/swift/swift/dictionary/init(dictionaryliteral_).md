
# init(dictionaryLiteral:)

Creates a dictionary initialized with a dictionary literal.
```swift
init(dictionaryLiteral elements: (Key, Value)...)
```

## Parameters

The key-value pairs that will make up the new dictionary. Each key in `elements` must be unique.
## Discussion

Do not call this initializer directly. It is called by the compiler to handle dictionary literals. To use a dictionary literal as the initial value of a dictionary, enclose a comma-separated list of key-value pairs in square brackets.
For example, the code sample below creates a dictionary with string keys and values.
```swift
let countryCodes = ["BR": "Brazil", "GH": "Ghana", "JP": "Japan"]
print(countryCodes)
// Prints "["BR": "Brazil", "JP": "Japan", "GH": "Ghana"]"
```

## Accessing Keys and Values

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:)-8rfql)
- [subscript(\_:default:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:default:))
- [index(forKey:)](https://docs.swift.org/latest/documentation/swift/dictionary/index(forkey:))
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:)-4bhoo)
- [keys](https://docs.swift.org/latest/documentation/swift/dictionary/keys-swift.property)
- [values](https://docs.swift.org/latest/documentation/swift/dictionary/values-swift.property)
- [first](https://docs.swift.org/latest/documentation/swift/dictionary/first)
- [randomElement()](https://docs.swift.org/latest/documentation/swift/dictionary/randomelement())
- [randomElement(using:)](https://docs.swift.org/latest/documentation/swift/dictionary/randomelement(using:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(_:))
- [indices](https://docs.swift.org/latest/documentation/swift/dictionary/indices)