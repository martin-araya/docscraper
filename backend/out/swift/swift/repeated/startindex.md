
# startIndex

The position of the first element in a nonempty collection.
```swift
var startIndex: Index { get }
```

## Discussion

In a `Repeated` collection, `startIndex` is always equal to zero. If the collection is empty, `startIndex` is equal to `endIndex`.