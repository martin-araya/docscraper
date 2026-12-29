
# CustomDebugStringConvertible

A type with a customized textual representation suitable for debugging purposes.
```swift
protocol CustomDebugStringConvertible
```

## Overview

Swift provides a default debugging textual representation for any type. That default representation is used by the `String(reflecting:)` initializer and the `debugPrint(_:)` function for types that don’t provide their own. To customize that representation, make your type conform to the `CustomDebugStringConvertible` protocol.
Because the `String(reflecting:)` initializer works for instances of *any* type, returning an instance’s `debugDescription` if the value passed conforms to `CustomDebugStringConvertible`, accessing a type’s `debugDescription` property directly or using `CustomDebugStringConvertible` as a generic constraint is discouraged.
Calling the `dump(_:_:_:_:)` function and printing in the debugger uses both `String(reflecting:)` and `Mirror(reflecting:)` to collect information about an instance. If you implement `CustomDebugStringConvertible` conformance for your custom type, you may want to consider providing a custom mirror by implementing `CustomReflectable` conformance, as well.
## Conforming to the CustomDebugStringConvertible Protocol

Add `CustomDebugStringConvertible` conformance to your custom types by defining a `debugDescription` property.
For example, this custom `Point` struct uses the default representation supplied by the standard library:
```swift
struct Point {
    let x: Int, y: Int
}

let p = Point(x: 21, y: 30)
print(String(reflecting: p))
// Prints "Point(x: 21, y: 30)"
```

After adding `CustomDebugStringConvertible` conformance by implementing the `debugDescription` property, `Point` provides its own custom debugging representation.
```swift
extension Point: CustomDebugStringConvertible {
    var debugDescription: String {
        return "(\(x), \(y))"
    }
}

print(String(reflecting: p))
// Prints "(21, 30)"
```

## Inherited By

[CodingKey](https://docs.swift.org/latest/documentation/swift/codingkey)
## Conforming Types

[AnyHashable](https://docs.swift.org/latest/documentation/swift/anyhashable) · [AnyKeyPath](https://docs.swift.org/latest/documentation/swift/anykeypath) · [Array](https://docs.swift.org/latest/documentation/swift/array) · [ArraySlice](https://docs.swift.org/latest/documentation/swift/arrayslice) · [AutoreleasingUnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/autoreleasingunsafemutablepointer) · [CVaListPointer](https://docs.swift.org/latest/documentation/swift/cvalistpointer) · [Character](https://docs.swift.org/latest/documentation/swift/character) · [ClosedRange](https://docs.swift.org/latest/documentation/swift/closedrange) · [CollectionOfOne](https://docs.swift.org/latest/documentation/swift/collectionofone) · [ContiguousArray](https://docs.swift.org/latest/documentation/swift/contiguousarray) · [DecodingError](https://docs.swift.org/latest/documentation/swift/decodingerror) · [Dictionary](https://docs.swift.org/latest/documentation/swift/dictionary) · [Dictionary.Keys](https://docs.swift.org/latest/documentation/swift/dictionary/keys-swift.struct) · [Dictionary.Values](https://docs.swift.org/latest/documentation/swift/dictionary/values-swift.struct) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [EncodingError](https://docs.swift.org/latest/documentation/swift/encodingerror) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [KeyPath](https://docs.swift.org/latest/documentation/swift/keypath) · [KeyValuePairs](https://docs.swift.org/latest/documentation/swift/keyvaluepairs) · [ObjectIdentifier](https://docs.swift.org/latest/documentation/swift/objectidentifier) · [OpaquePointer](https://docs.swift.org/latest/documentation/swift/opaquepointer) · [Optional](https://docs.swift.org/latest/documentation/swift/optional) · [PartialKeyPath](https://docs.swift.org/latest/documentation/swift/partialkeypath) · [Range](https://docs.swift.org/latest/documentation/swift/range) · [ReferenceWritableKeyPath](https://docs.swift.org/latest/documentation/swift/referencewritablekeypath) · [SIMD16](https://docs.swift.org/latest/documentation/swift/simd16) · [SIMD2](https://docs.swift.org/latest/documentation/swift/simd2) · [SIMD3](https://docs.swift.org/latest/documentation/swift/simd3) · [SIMD32](https://docs.swift.org/latest/documentation/swift/simd32) · [SIMD4](https://docs.swift.org/latest/documentation/swift/simd4) · [SIMD64](https://docs.swift.org/latest/documentation/swift/simd64) · [SIMD8](https://docs.swift.org/latest/documentation/swift/simd8) · [Set](https://docs.swift.org/latest/documentation/swift/set) · [StaticBigInt](https://docs.swift.org/latest/documentation/swift/staticbigint) · [StaticString](https://docs.swift.org/latest/documentation/swift/staticstring) · [String](https://docs.swift.org/latest/documentation/swift/string) · [String.Index](https://docs.swift.org/latest/documentation/swift/string/index) · [String.UTF16View](https://docs.swift.org/latest/documentation/swift/string/utf16view) · [String.UTF8View](https://docs.swift.org/latest/documentation/swift/string/utf8view) · [String.UnicodeScalarView](https://docs.swift.org/latest/documentation/swift/string/unicodescalarview) · [Substring](https://docs.swift.org/latest/documentation/swift/substring) · [Unicode.Scalar](https://docs.swift.org/latest/documentation/swift/unicode/scalar) · [UnsafeBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafebufferpointer) · [UnsafeMutableBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablebufferpointer) · [UnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/unsafemutablepointer) · [UnsafeMutableRawBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablerawbufferpointer) · [UnsafeMutableRawPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablerawpointer) · [UnsafePointer](https://docs.swift.org/latest/documentation/swift/unsafepointer) · [UnsafeRawBufferPointer](https://docs.swift.org/latest/documentation/swift/unsaferawbufferpointer) · [UnsafeRawPointer](https://docs.swift.org/latest/documentation/swift/unsaferawpointer) · [WordPair](https://docs.swift.org/latest/documentation/synchronization/wordpair) · [WritableKeyPath](https://docs.swift.org/latest/documentation/swift/writablekeypath)
## String Representation

- [CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible)
- [LosslessStringConvertible](https://docs.swift.org/latest/documentation/swift/losslessstringconvertible)