
# skipBack(by:)

Move `currentCodeUnitOffset` to the start of the previous `n` scalars, without decoding them.
```swift
@lifetime(self: copy self) mutating func skipBack(by n: Int) -> Int
```

## Discussion

Returns the number of `Unicode.Scalar`s skipped over, which can be fewer than `n` if at the start of the UTF8Span.
O(n)