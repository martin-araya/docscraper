
# startIndex

The position of the first code unit if the UTF-8 view is nonempty.
```swift
var startIndex: Index { get }
```

## Discussion

If the UTF-8 view is empty, `startIndex` is equal to `endIndex`.