
# extracting(last:)

Returns a span containing the trailing bytes of the span, up to the given maximum length.
```swift
@lifetime(copy self) func extracting(last maxLength: Int) -> RawSpan
```

## Parameters

The maximum number of bytes to return. `maxLength` must be greater than or equal to zero.
## Return Value

A span with at most `maxLength` bytes.
## Discussion

If the maximum length exceeds the length of this span, the result contains all the bytes.
The returned span’s first byte is always at offset 0; unlike buffer slices, extracted spans do not share their indices with the span from which they are extracted.
O(1)