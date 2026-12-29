
# makeUnicodeScalarIterator()

Returns an iterator that will decode the code units into `Unicode.Scalar`s.
```swift
@lifetime(copy self) func makeUnicodeScalarIterator() -> UnicodeScalarIterator
```

## Discussion

The resulting iterator has the same lifetime constraints as `self`.