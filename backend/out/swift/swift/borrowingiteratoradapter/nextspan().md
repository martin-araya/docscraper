
# nextSpan()

Returns a span over the next group of elements that are ready to by visited, up to the specifed maximum.
```swift
@_lifetime(&self) @_lifetime(self: copy self) @export(implementation) mutating func nextSpan() throws(Failure) -> Span<Element>
```