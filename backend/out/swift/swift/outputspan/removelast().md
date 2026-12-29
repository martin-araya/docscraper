
# removeLast()

Remove the last initialized element from this span.
```swift
@lifetime(self: copy self) mutating func removeLast() -> Element
```

## Return Value

The removed element.
## Discussion

Returns the last element. The `OutputSpan` must not be empty.