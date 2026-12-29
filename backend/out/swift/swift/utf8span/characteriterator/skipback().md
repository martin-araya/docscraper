
# skipBack()

Move `currentCodeUnitOffset` to the start of the previous `Character`, without constructing it.
```swift
@lifetime(self: copy self) mutating func skipBack() -> Int
```

## Discussion

Returns the number of `Character`s skipped over, which can be 0 if at the start of the UTF8Span.