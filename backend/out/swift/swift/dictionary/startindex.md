
# startIndex

The position of the first element in a nonempty dictionary.
```swift
var startIndex: Index { get }
```

## Discussion

If the collection is empty, `startIndex` is equal to `endIndex`.
Amortized O(1) if the dictionary does not wrap a bridged `NSDictionary`. If the dictionary wraps a bridged `NSDictionary`, the performance is unspecified.