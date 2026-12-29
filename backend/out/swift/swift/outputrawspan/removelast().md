
# removeLast()

Remove the last byte from this span.
```swift
@discardableResult @lifetime(self: copy self) mutating func removeLast() -> UInt8
```

## Return Value

The removed byte.
## Discussion

Returns the last byte. The `OutputRawSpan` must not be empty.