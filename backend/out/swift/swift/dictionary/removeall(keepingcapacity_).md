
# removeAll(keepingCapacity:)

Removes all key-value pairs from the dictionary.
```swift
mutating func removeAll(keepingCapacity keepCapacity: Bool = false)
```

## Parameters

Whether the dictionary should keep its underlying buffer. If you pass `true`, the operation preserves the buffer capacity that the collection has, otherwise the underlying buffer is released.  The default is `false`.
## Discussion

Calling this method invalidates all indices with respect to the dictionary.
O(*n*), where *n* is the number of key-value pairs in the dictionary.
## Removing Keys and Values

- [filter(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/filter(_:))
- [removeValue(forKey:)](https://docs.swift.org/latest/documentation/swift/dictionary/removevalue(forkey:))
- [remove(at:)](https://docs.swift.org/latest/documentation/swift/dictionary/remove(at:))