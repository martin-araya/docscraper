
# parseScalar(from:)

Parses a single Unicode scalar value from `input`.
```swift
mutating func parseScalar<I>(from input: inout I) -> Unicode.ParseResult<Encoding.EncodedScalar> where I : IteratorProtocol, I.Element == UInt32
```