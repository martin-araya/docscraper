
# AsyncThrowingFlatMapSequence

An asynchronous sequence that concatenates the results of calling a given error-throwing transformation with each element of this sequence.
```swift
struct AsyncThrowingFlatMapSequence<Base, SegmentOfResult> where Base : AsyncSequence, SegmentOfResult : AsyncSequence
```

## Conforms To

[AsyncSequence](https://docs.swift.org/latest/documentation/swift/asyncsequence) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Transforming a Sequence

- [map(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/map(_:)-1q1k3)
- [AsyncMapSequence](https://docs.swift.org/latest/documentation/swift/asyncmapsequence)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/map(_:)-70wgb)
- [AsyncThrowingMapSequence](https://docs.swift.org/latest/documentation/swift/asyncthrowingmapsequence)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/compactmap(_:)-gfdq)
- [AsyncCompactMapSequence](https://docs.swift.org/latest/documentation/swift/asynccompactmapsequence)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/compactmap(_:)-1f8zn)
- [AsyncThrowingCompactMapSequence](https://docs.swift.org/latest/documentation/swift/asyncthrowingcompactmapsequence)
- [AsyncFlatMapSequence](https://docs.swift.org/latest/documentation/swift/asyncflatmapsequence)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-5rn1j)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-54rrt)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-4bl9a)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-5j8ra)
- [reduce(\_:\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/reduce(_:_:))
- [reduce(into:\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/reduce(into:_:))