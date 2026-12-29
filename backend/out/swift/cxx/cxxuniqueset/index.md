
# CxxUniqueSet

A C++ type that represents a set of unique values.
```swift
protocol CxxUniqueSet<Element> : CxxSet where Self.InsertionResult : CxxPair, Self.RawMutableIterator == Self.InsertionResult.First, Self.InsertionResult.Second == Bool
```

## Overview

C++ standard library types such as `std::set` and `std::unordered_set` conform to this protocol.
## Inherits From

[CxxSet](https://docs.swift.org/latest/documentation/cxx/cxxset) · [ExpressibleByArrayLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyarrayliteral)
## Collections

- [CxxDictionary](https://docs.swift.org/latest/documentation/cxx/cxxdictionary)
- [CxxRandomAccessCollection](https://docs.swift.org/latest/documentation/cxx/cxxrandomaccesscollection)
- [CxxMutableRandomAccessCollection](https://docs.swift.org/latest/documentation/cxx/cxxmutablerandomaccesscollection)
- [CxxVector](https://docs.swift.org/latest/documentation/cxx/cxxvector)
- [CxxSet](https://docs.swift.org/latest/documentation/cxx/cxxset)
- [CxxPair](https://docs.swift.org/latest/documentation/cxx/cxxpair)
- [CxxConvertibleToCollection](https://docs.swift.org/latest/documentation/cxx/cxxconvertibletocollection)