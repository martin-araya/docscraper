
# UnicodeCodec

A Unicode encoding form that translates between Unicode scalar values and form-specific code units.
```swift
protocol UnicodeCodec : _UnicodeEncoding
```

## Overview

The `UnicodeCodec` protocol declares methods that decode code unit sequences into Unicode scalar values and encode Unicode scalar values into code unit sequences. The standard library implements codecs for the UTF-8, UTF-16, and UTF-32 encoding schemes as the `UTF8`, `UTF16`, and `UTF32` types, respectively. Use the `Unicode.Scalar` type to work with decoded Unicode scalar values.
## Conforming Types

[Unicode.UTF16](https://docs.swift.org/latest/documentation/swift/unicode/utf16) · [Unicode.UTF32](https://docs.swift.org/latest/documentation/swift/unicode/utf32) · [Unicode.UTF8](https://docs.swift.org/latest/documentation/swift/unicode/utf8)
## Unicode Codecs

- [Unicode.ASCII](https://docs.swift.org/latest/documentation/swift/unicode/ascii)
- [Unicode.UTF8](https://docs.swift.org/latest/documentation/swift/unicode/utf8)
- [Unicode.UTF16](https://docs.swift.org/latest/documentation/swift/unicode/utf16)
- [Unicode.UTF32](https://docs.swift.org/latest/documentation/swift/unicode/utf32)
- [UnicodeDecodingResult](https://docs.swift.org/latest/documentation/swift/unicodedecodingresult)
- [Unicode.ParseResult](https://docs.swift.org/latest/documentation/swift/unicode/parseresult)