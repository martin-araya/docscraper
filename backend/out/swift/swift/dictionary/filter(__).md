
# filter(\_:)

Returns a new dictionary containing the key-value pairs of the dictionary that satisfy the given predicate.
```swift
consuming func filter<E>(_ isIncluded: (Element) throws(E) -> Bool) throws(E) -> [Key : Value] where E : Error
```

## Parameters

A closure that takes a key-value pair as its argument and returns a Boolean value indicating whether the pair should be included in the returned dictionary.
## Return Value

A dictionary of the key-value pairs that `isIncluded` allows.
## Removing Keys and Values

- [removeValue(forKey:)](https://docs.swift.org/latest/documentation/swift/dictionary/removevalue(forkey:))
- [remove(at:)](https://docs.swift.org/latest/documentation/swift/dictionary/remove(at:))
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/dictionary/removeall(keepingcapacity:))