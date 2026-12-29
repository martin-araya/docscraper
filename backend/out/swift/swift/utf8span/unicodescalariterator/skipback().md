
# skipBack()

Move `currentCodeUnitOffset` to the start of the previous scalar, without decoding it.
```swift
@lifetime(self: copy self) mutating func skipBack() -> Int
```

## Discussion

Returns the number of `Unicode.Scalar`s skipped over, which can be 0 if at the start of the UTF8Span.
O(1)