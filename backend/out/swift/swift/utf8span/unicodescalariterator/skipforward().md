
# skipForward()

Advance `currentCodeUnitOffset` to the end of the current scalar, without decoding it.
```swift
@lifetime(self: copy self) mutating func skipForward() -> Int
```

## Discussion

Returns the number of `Unicode.Scalar`s skipped over, which can be 0 if at the end of the UTF8Span.
O(1)