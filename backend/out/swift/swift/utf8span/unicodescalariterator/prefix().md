
# prefix()

Returns the UTF8Span containing all the content up to the iterator’s current position.
```swift
@lifetime(copy self) func prefix() -> UTF8Span
```

## Discussion

The resultant `UTF8Span` has the same lifetime constraints as `self`.
O(1)