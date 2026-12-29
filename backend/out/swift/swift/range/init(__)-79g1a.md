
# init(\_:)

Creates an instance equivalent to the given `ClosedRange`.
```swift
init(_ other: ClosedRange<Bound>)
```

## Parameters

A closed range to convert to a `Range` instance.
## Discussion

An equivalent range must be representable as an instance of Range. For example, passing a closed range with an upper bound of `Int.max` triggers a runtime error, because the resulting half-open range would require an upper bound of `` Int.max + 1 ``, which is not representable as an `Int`.
## Creating a Range

- [..\<(\_:\_:)](https://docs.swift.org/latest/documentation/swift/comparable/'.._(_:_:))