
# ConvertibleFromBytes

A protocol for types whose memory can safely be populated from raw bytes, resulting in a valid instance.
```swift
protocol ConvertibleFromBytes : BitwiseCopyable
```

## Overview

A type can conform to ConvertibleFromBytes if every bit pattern for every byte of its stored properties is valid. Note that this allows conformances for types with internal or trailing padding. A conformer to ConvertibleFromBytes must not have semantic constraints on the values of its stored properties. All its stored properties must themselves conform to ConvertibleFromBytes.
## Inherits From

[BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable)
## Conforming Types

[CollectionOfOne](https://docs.swift.org/latest/documentation/swift/collectionofone) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [Duration](https://docs.swift.org/latest/documentation/swift/duration) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [InlineArray](https://docs.swift.org/latest/documentation/swift/inlinearray) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int128](https://docs.swift.org/latest/documentation/swift/int128) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8) · [PartialRangeFrom](https://docs.swift.org/latest/documentation/swift/partialrangefrom) · [PartialRangeFrom.Iterator](https://docs.swift.org/latest/documentation/swift/partialrangefrom/iterator) · [PartialRangeThrough](https://docs.swift.org/latest/documentation/swift/partialrangethrough) · [PartialRangeUpTo](https://docs.swift.org/latest/documentation/swift/partialrangeupto) · [SIMD16](https://docs.swift.org/latest/documentation/swift/simd16) · [SIMD2](https://docs.swift.org/latest/documentation/swift/simd2) · [SIMD3](https://docs.swift.org/latest/documentation/swift/simd3) · [SIMD32](https://docs.swift.org/latest/documentation/swift/simd32) · [SIMD4](https://docs.swift.org/latest/documentation/swift/simd4) · [SIMD64](https://docs.swift.org/latest/documentation/swift/simd64) · [SIMD8](https://docs.swift.org/latest/documentation/swift/simd8) · [UInt](https://docs.swift.org/latest/documentation/swift/uint) · [UInt128](https://docs.swift.org/latest/documentation/swift/uint128) · [UInt16](https://docs.swift.org/latest/documentation/swift/uint16) · [UInt32](https://docs.swift.org/latest/documentation/swift/uint32) · [UInt64](https://docs.swift.org/latest/documentation/swift/uint64) · [UInt8](https://docs.swift.org/latest/documentation/swift/uint8)
## Safe Access to Raw Bytes

- [FullyInhabited](https://docs.swift.org/latest/documentation/swift/fullyinhabited)
- [ConvertibleToBytes](https://docs.swift.org/latest/documentation/swift/convertibletobytes)
- [ByteOrder](https://docs.swift.org/latest/documentation/swift/byteorder)
- [bitCast(\_:to:)](https://docs.swift.org/latest/documentation/swift/bitcast(_:to:))