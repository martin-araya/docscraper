
# TextOutputStreamable

A source of text-streaming operations.
```swift
protocol TextOutputStreamable
```

## Overview

Instances of types that conform to the `TextOutputStreamable` protocol can write their value to instances of any type that conforms to the `TextOutputStream` protocol. The Swift standard library’s text-related types, `String`, `Character`, and `Unicode.Scalar`, all conform to `TextOutputStreamable`.
## Conforming to the TextOutputStreamable Protocol

To add `TextOutputStreamable` conformance to a custom type, implement the required `write(to:)` method. Call the given output stream’s `write(_:)` method in your implementation.
## Inherited By

[StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol)
## Conforming Types

[Character](https://docs.swift.org/latest/documentation/swift/character) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [String](https://docs.swift.org/latest/documentation/swift/string) · [Substring](https://docs.swift.org/latest/documentation/swift/substring) · [Unicode.Scalar](https://docs.swift.org/latest/documentation/swift/unicode/scalar)
## Streams

- [TextOutputStream](https://docs.swift.org/latest/documentation/swift/textoutputstream)