
# init(\_:)

Creates a C++ map containing the elements of a Swift Dictionary.
```swift
init(_ dictionary: Dictionary<Key, Value>) where Self.Key : Hashable
```

## Discussion

This initializes the map by copying every key and value of the dictionary.
O(*n*), where *n* is the number of entries in the Swift dictionary