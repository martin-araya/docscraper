
# repeatElement(\_:count:)

Creates a collection containing the specified number of the given element.
```swift
func repeatElement<T>(_ element: T, count n: Int) -> Repeated<T>
```

## Parameters

The element to repeat.
The number of times to repeat `element`.
## Return Value

A collection that contains `count` elements that are all `element`.
## Discussion

The following example creates a `Repeated<Int>` collection containing five zeroes:
```swift
let zeroes = repeatElement(0, count: 5)
for x in zeroes {
    print(x)
}
// 0
// 0
// 0
// 0
// 0
```

## Special-Use Collections

- [CollectionOfOne](https://docs.swift.org/latest/documentation/swift/collectionofone)
- [EmptyCollection](https://docs.swift.org/latest/documentation/swift/emptycollection)
- [KeyValuePairs](https://docs.swift.org/latest/documentation/swift/keyvaluepairs)
- [DictionaryLiteral](https://docs.swift.org/latest/documentation/swift/dictionaryliteral)