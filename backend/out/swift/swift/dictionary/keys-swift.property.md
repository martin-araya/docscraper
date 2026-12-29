
# keys

A collection containing just the keys of the dictionary.
```swift
var keys: Keys { get }
```

## Discussion

When iterated over, keys appear in this collection in the same order as they occur in the dictionary’s key-value pairs. Each key in the keys collection has a unique value.
```swift
let countryCodes = ["BR": "Brazil", "GH": "Ghana", "JP": "Japan"]
print(countryCodes)
// Prints "["BR": "Brazil", "JP": "Japan", "GH": "Ghana"]"

for k in countryCodes.keys {
    print(k)
}
// Prints "BR"
// Prints "JP"
// Prints "GH"
```

## Accessing Keys and Values

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:)-8rfql)
- [subscript(\_:default:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:default:))
- [index(forKey:)](https://docs.swift.org/latest/documentation/swift/dictionary/index(forkey:))
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:)-4bhoo)
- [values](https://docs.swift.org/latest/documentation/swift/dictionary/values-swift.property)
- [first](https://docs.swift.org/latest/documentation/swift/dictionary/first)
- [randomElement()](https://docs.swift.org/latest/documentation/swift/dictionary/randomelement())
- [randomElement(using:)](https://docs.swift.org/latest/documentation/swift/dictionary/randomelement(using:))
- [init(dictionaryLiteral:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(dictionaryliteral:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(_:))
- [indices](https://docs.swift.org/latest/documentation/swift/dictionary/indices)