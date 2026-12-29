
# byteCount

The number of bytes in the span.
```swift
var byteCount: Int { get }
```

## Discussion

To check whether the span is empty, use its `isEmpty` property instead of comparing `byteCount` to zero.
O(1)