
# CustomStringConvertible

A type with a customized textual representation.
```swift
protocol CustomStringConvertible
```

## Overview

Types that conform to the `CustomStringConvertible` protocol can provide their own representation to be used when converting an instance to a string. The `String(describing:)` initializer is the preferred way to convert an instance of *any* type to a string. If the passed instance conforms to `CustomStringConvertible`, the `String(describing:)` initializer and the `print(_:)` function use the instance’s custom `description` property.
Accessing a type’s `description` property directly or using `CustomStringConvertible` as a generic constraint is discouraged.
## Conforming to the CustomStringConvertible Protocol

Add `CustomStringConvertible` conformance to your custom types by defining a `description` property.
For example, this custom `Point` struct uses the default representation supplied by the standard library:
```swift
struct Point {
    let x: Int, y: Int
}

let p = Point(x: 21, y: 30)
print(p)
// Prints "Point(x: 21, y: 30)"
```

After implementing the `description` property and declaring `CustomStringConvertible` conformance, the `Point` type provides its own custom representation.
```swift
extension Point: CustomStringConvertible {
    var description: String {
        return "(\(x), \(y))"
    }
}

print(p)
// Prints "(21, 30)"
```

## Inherited By

[BinaryInteger](https://docs.swift.org/latest/documentation/swift/binaryinteger) · [CodingKey](https://docs.swift.org/latest/documentation/swift/codingkey) · [FixedWidthInteger](https://docs.swift.org/latest/documentation/swift/fixedwidthinteger) · [LosslessStringConvertible](https://docs.swift.org/latest/documentation/swift/losslessstringconvertible) · [SIMD](https://docs.swift.org/latest/documentation/swift/simd) · [SignedInteger](https://docs.swift.org/latest/documentation/swift/signedinteger) · [StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol) · [UnsignedInteger](https://docs.swift.org/latest/documentation/swift/unsignedinteger)
## Conforming Types

[AnyHashable](https://docs.swift.org/latest/documentation/swift/anyhashable) · [Array](https://docs.swift.org/latest/documentation/swift/array) · [Array.DifferentiableView](https://docs.swift.org/latest/documentation/swift/array/differentiableview) · [ArraySlice](https://docs.swift.org/latest/documentation/swift/arrayslice) · [AtomicLoadOrdering](https://docs.swift.org/latest/documentation/synchronization/atomicloadordering) · [AtomicStoreOrdering](https://docs.swift.org/latest/documentation/synchronization/atomicstoreordering) · [AtomicUpdateOrdering](https://docs.swift.org/latest/documentation/synchronization/atomicupdateordering) · [Backtrace](https://docs.swift.org/latest/documentation/runtime/backtrace) · [Backtrace.Address](https://docs.swift.org/latest/documentation/runtime/backtrace/address) · [Backtrace.Frame](https://docs.swift.org/latest/documentation/runtime/backtrace/frame) · [Backtrace.Image](https://docs.swift.org/latest/documentation/runtime/backtrace/image) · [Bool](https://docs.swift.org/latest/documentation/swift/bool) · [Character](https://docs.swift.org/latest/documentation/swift/character) · [ClosedRange](https://docs.swift.org/latest/documentation/swift/closedrange) · [ContiguousArray](https://docs.swift.org/latest/documentation/swift/contiguousarray) · [DefaultStringInterpolation](https://docs.swift.org/latest/documentation/swift/defaultstringinterpolation) · [Dictionary](https://docs.swift.org/latest/documentation/swift/dictionary) · [Dictionary.Keys](https://docs.swift.org/latest/documentation/swift/dictionary/keys-swift.struct) · [Dictionary.Values](https://docs.swift.org/latest/documentation/swift/dictionary/values-swift.struct) · [DiscontiguousSlice](https://docs.swift.org/latest/documentation/swift/discontiguousslice) · [DiscontiguousSlice.Index](https://docs.swift.org/latest/documentation/swift/discontiguousslice/index) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [Duration](https://docs.swift.org/latest/documentation/swift/duration) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [ImageMap](https://docs.swift.org/latest/documentation/runtime/imagemap) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int128](https://docs.swift.org/latest/documentation/swift/int128) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8) · [KeyValuePairs](https://docs.swift.org/latest/documentation/swift/keyvaluepairs) · [Mirror](https://docs.swift.org/latest/documentation/swift/mirror) · [Range](https://docs.swift.org/latest/documentation/swift/range) · [RangeSet](https://docs.swift.org/latest/documentation/swift/rangeset) · [RangeSet.Ranges](https://docs.swift.org/latest/documentation/swift/rangeset/ranges-swift.struct) · [RemoteCallTarget](https://docs.swift.org/latest/documentation/distributed/remotecalltarget) · [SIMD16](https://docs.swift.org/latest/documentation/swift/simd16) · [SIMD2](https://docs.swift.org/latest/documentation/swift/simd2) · [SIMD3](https://docs.swift.org/latest/documentation/swift/simd3) · [SIMD32](https://docs.swift.org/latest/documentation/swift/simd32) · [SIMD4](https://docs.swift.org/latest/documentation/swift/simd4) · [SIMD64](https://docs.swift.org/latest/documentation/swift/simd64) · [SIMD8](https://docs.swift.org/latest/documentation/swift/simd8) · [SIMDMask](https://docs.swift.org/latest/documentation/swift/simdmask) · [Set](https://docs.swift.org/latest/documentation/swift/set) · [StaticString](https://docs.swift.org/latest/documentation/swift/staticstring) · [String](https://docs.swift.org/latest/documentation/swift/string) · [String.UTF16View](https://docs.swift.org/latest/documentation/swift/string/utf16view) · [String.UTF8View](https://docs.swift.org/latest/documentation/swift/string/utf8view) · [String.UnicodeScalarView](https://docs.swift.org/latest/documentation/swift/string/unicodescalarview) · [Substring](https://docs.swift.org/latest/documentation/swift/substring) · [SymbolicatedBacktrace](https://docs.swift.org/latest/documentation/runtime/symbolicatedbacktrace) · [SymbolicatedBacktrace.Frame](https://docs.swift.org/latest/documentation/runtime/symbolicatedbacktrace/frame) · [SymbolicatedBacktrace.SourceLocation](https://docs.swift.org/latest/documentation/runtime/symbolicatedbacktrace/sourcelocation) · [SymbolicatedBacktrace.Symbol](https://docs.swift.org/latest/documentation/runtime/symbolicatedbacktrace/symbol) · [TaskLocal](https://docs.swift.org/latest/documentation/swift/tasklocal) · [TaskPriority](https://docs.swift.org/latest/documentation/swift/taskpriority) · [UInt](https://docs.swift.org/latest/documentation/swift/uint) · [UInt128](https://docs.swift.org/latest/documentation/swift/uint128) · [UInt16](https://docs.swift.org/latest/documentation/swift/uint16) · [UInt32](https://docs.swift.org/latest/documentation/swift/uint32) · [UInt64](https://docs.swift.org/latest/documentation/swift/uint64) · [UInt8](https://docs.swift.org/latest/documentation/swift/uint8) · [Unicode.Scalar](https://docs.swift.org/latest/documentation/swift/unicode/scalar) · [Unicode.UTF8.ValidationError](https://docs.swift.org/latest/documentation/swift/unicode/utf8/validationerror) · [Unicode.UTF8.ValidationError.Kind](https://docs.swift.org/latest/documentation/swift/unicode/utf8/validationerror/kind-swift.struct) · [UnownedJob](https://docs.swift.org/latest/documentation/swift/unownedjob) · [WordPair](https://docs.swift.org/latest/documentation/synchronization/wordpair)
## String Representation

- [LosslessStringConvertible](https://docs.swift.org/latest/documentation/swift/losslessstringconvertible)
- [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible)