
# extracting(droppingLast:)

Returns a span over all but the given number of trailing bytes.
```swift
@lifetime(copy self) func extracting(droppingLast k: Int) -> RawSpan
```

## Parameters

The number of bytes to drop off the end of the span. `k` must be greater than or equal to zero.
## Return Value

A span leaving off the specified number of bytes at the end.
## Discussion

If the number of bytes to drop exceeds the number of bytes in the span, the result is an empty span.
The returned span’s first byte is always at offset 0; unlike buffer slices, extracted spans do not share their indices with the span from which they are extracted.
O(1)