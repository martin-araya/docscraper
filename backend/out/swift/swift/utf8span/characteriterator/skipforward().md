
# skipForward()

Advance `currentCodeUnitOffset` to the end of the current `Character`, without constructing it.
```swift
@lifetime(self: copy self) mutating func skipForward() -> Int
```

## Discussion

Returns the number of `Character`s skipped over, which can be 0 if at the end of the UTF8Span.