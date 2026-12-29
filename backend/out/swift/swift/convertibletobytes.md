
# ConvertibleToBytes

A protocol for types whose memory can safely be read as individual raw bytes.
```swift
protocol ConvertibleToBytes
```

## Overview

A type can conform to ConvertibleToBytes if its memory representation includes no padding. The sum of the size of its stored properties must be equal to its stride.
A type that conforms to ConvertibleToBytes must have:
- one or more stored properties,
- all of its stored properties have a type which conforms to `ConvertibleToBytes`,
- its stored properties are stored contiguously in memory, with no padding,
- none of its values disregards a subset of its bytes, making most enums ineligible.

## Conforming Types

[Bool](https://docs.swift.org/latest/documentation/swift/bool) · [ClosedRange](https://docs.swift.org/latest/documentation/swift/closedrange) · [CollectionOfOne](https://docs.swift.org/latest/documentation/swift/collectionofone) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [Duration](https://docs.swift.org/latest/documentation/swift/duration) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [InlineArray](https://docs.swift.org/latest/documentation/swift/inlinearray) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int128](https://docs.swift.org/latest/documentation/swift/int128) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8) · [ObjectIdentifier](https://docs.swift.org/latest/documentation/swift/objectidentifier) · [OpaquePointer](https://docs.swift.org/latest/documentation/swift/opaquepointer) · [PartialRangeFrom](https://docs.swift.org/latest/documentation/swift/partialrangefrom) · [PartialRangeFrom.Iterator](https://docs.swift.org/latest/documentation/swift/partialrangefrom/iterator) · [PartialRangeThrough](https://docs.swift.org/latest/documentation/swift/partialrangethrough) · [PartialRangeUpTo](https://docs.swift.org/latest/documentation/swift/partialrangeupto) · [Range](https://docs.swift.org/latest/documentation/swift/range) · [SIMD16](https://docs.swift.org/latest/documentation/swift/simd16) · [SIMD2](https://docs.swift.org/latest/documentation/swift/simd2) · [SIMD32](https://docs.swift.org/latest/documentation/swift/simd32) · [SIMD4](https://docs.swift.org/latest/documentation/swift/simd4) · [SIMD64](https://docs.swift.org/latest/documentation/swift/simd64) · [SIMD8](https://docs.swift.org/latest/documentation/swift/simd8) · [UInt](https://docs.swift.org/latest/documentation/swift/uint) · [UInt128](https://docs.swift.org/latest/documentation/swift/uint128) · [UInt16](https://docs.swift.org/latest/documentation/swift/uint16) · [UInt32](https://docs.swift.org/latest/documentation/swift/uint32) · [UInt64](https://docs.swift.org/latest/documentation/swift/uint64) · [UInt8](https://docs.swift.org/latest/documentation/swift/uint8) · [UnsafeBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafebufferpointer) · [UnsafeMutableBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablebufferpointer) · [UnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/unsafemutablepointer) · [UnsafeMutableRawBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablerawbufferpointer) · [UnsafeMutableRawPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablerawpointer) · [UnsafePointer](https://docs.swift.org/latest/documentation/swift/unsafepointer) · [UnsafeRawBufferPointer](https://docs.swift.org/latest/documentation/swift/unsaferawbufferpointer) · [UnsafeRawPointer](https://docs.swift.org/latest/documentation/swift/unsaferawpointer)
## Safe Access to Raw Bytes

- [FullyInhabited](https://docs.swift.org/latest/documentation/swift/fullyinhabited)
- [ConvertibleFromBytes](https://docs.swift.org/latest/documentation/swift/convertiblefrombytes)
- [ByteOrder](https://docs.swift.org/latest/documentation/swift/byteorder)
- [bitCast(\_:to:)](https://docs.swift.org/latest/documentation/swift/bitcast(_:to:))