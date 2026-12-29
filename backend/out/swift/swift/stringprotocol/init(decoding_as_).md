
# init(decoding:as:)

Creates a string from the given Unicode code units in the specified encoding.
```swift
init<C, Encoding>(decoding codeUnits: C, as sourceEncoding: Encoding.Type) where C : Collection, Encoding : _UnicodeEncoding, C.Element == Encoding.CodeUnit
```

## Parameters

A collection of code units encoded in the encoding specified in `sourceEncoding`.
The encoding in which `codeUnits` should be interpreted.