
# endIndex

The dictionary’s “past the end” position—that is, the position one greater than the last valid subscript argument.
```swift
var endIndex: Index { get }
```

## Discussion

If the collection is empty, `endIndex` is equal to `startIndex`.
Amortized O(1) if the dictionary does not wrap a bridged `NSDictionary`; otherwise, the performance is unspecified.