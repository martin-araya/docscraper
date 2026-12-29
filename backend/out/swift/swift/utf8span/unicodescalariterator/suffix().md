
# suffix()

Returns the UTF8Span containing all the content after the iterator’s current position.
```swift
@lifetime(copy self) func suffix() -> UTF8Span
```

## Discussion

The resultant `UTF8Span` has the same lifetime constraints as `self`.
O(1)