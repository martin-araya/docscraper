
# encode(contentsOf:)

Encodes the elements of the given sequence.
```swift
mutating func encode<T>(contentsOf sequence: T) throws where T : Sequence, T.Element : Encodable
```

## Parameters

The sequences whose contents to encode.
## Discussion

An error if any of the contained values throws an error.