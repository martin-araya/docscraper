
# remove(at:)

Removes and returns the key-value pair at the specified index.
```swift
@discardableResult mutating func remove(at index: Index) -> Element
```

## Parameters

The position of the key-value pair to remove. `index` must be a valid index of the dictionary, and must not equal the dictionary’s end index.
## Return Value

The key-value pair that correspond to `index`.
## Discussion

Calling this method invalidates any existing indices for use with this dictionary.
O(*n*), where *n* is the number of key-value pairs in the dictionary.
## Removing Keys and Values

- [filter(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/filter(_:))
- [removeValue(forKey:)](https://docs.swift.org/latest/documentation/swift/dictionary/removevalue(forkey:))
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/dictionary/removeall(keepingcapacity:))