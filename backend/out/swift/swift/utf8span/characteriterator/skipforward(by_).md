
# skipForward(by:)

Advance `currentCodeUnitOffset` to the end of `n` `Characters`, without constructing them.
```swift
@lifetime(self: copy self) mutating func skipForward(by n: Int) -> Int
```

## Discussion

Returns the number of `Character`s skipped over, which can be fewer than `n` if at the end of the UTF8Span.