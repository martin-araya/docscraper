
# subscript(\_:)

Accesses the key-value pair at the specified position.
```swift
subscript(position: Index) -> Element { get }
```

## Parameters

The position of the key-value pair to access. `position` must be a valid index of the dictionary and not equal to `endIndex`.
## Return Value

A two-element tuple with the key and value corresponding to `position`.
## Overview

This subscript takes an index into the dictionary, instead of a key, and returns the corresponding key-value pair as a tuple. When performing collection-based operations that return an index into a dictionary, use this subscript with the resulting value.
For example, to find the key for a particular value in a dictionary, use the `firstIndex(where:)` method.
```swift
let countryCodes = ["BR": "Brazil", "GH": "Ghana", "JP": "Japan"]
if let index = countryCodes.firstIndex(where: { $0.value == "Japan" }) {
    print(countryCodes[index])
    print("Japan's country code is '\(countryCodes[index].key)'.")
} else {
    print("Didn't find 'Japan' as a value in the dictionary.")
}
// Prints "(key: "JP", value: "Japan")"
// Prints "Japan's country code is 'JP'."
```

## Accessing Keys and Values

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:)-8rfql)
- [subscript(\_:default:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:default:))
- [index(forKey:)](https://docs.swift.org/latest/documentation/swift/dictionary/index(forkey:))
- [keys](https://docs.swift.org/latest/documentation/swift/dictionary/keys-swift.property)
- [values](https://docs.swift.org/latest/documentation/swift/dictionary/values-swift.property)
- [first](https://docs.swift.org/latest/documentation/swift/dictionary/first)
- [randomElement()](https://docs.swift.org/latest/documentation/swift/dictionary/randomelement())
- [randomElement(using:)](https://docs.swift.org/latest/documentation/swift/dictionary/randomelement(using:))
- [init(dictionaryLiteral:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(dictionaryliteral:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(_:))
- [indices](https://docs.swift.org/latest/documentation/swift/dictionary/indices)