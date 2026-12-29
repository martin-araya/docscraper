
# ==(\_:\_:)

Returns a Boolean value indicating whether the left-hand-side argument is `nil`.
```swift
static func == (lhs: borrowing Wrapped?, rhs: _OptionalNilComparisonType) -> Bool
```

## Parameters

A value to compare to `nil`.
A `nil` literal.
## Discussion

You can use this equal-to operator (`==`) to test whether an optional instance is `nil` even when the wrapped value’s type does not conform to the `Equatable` protocol.
The following example declares the `stream` variable as an optional instance of a hypothetical `DataStream` type. Although `DataStream` is not an `Equatable` type, this operator allows checking whether `stream` is `nil`.
```swift
var stream: DataStream? = nil
if stream == nil {
    print("No data stream is configured.")
}
// Prints "No data stream is configured."
```

## Comparing Optional Values

- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/optional/==(_:_:)-m6x)
- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/optional/==(_:_:)-1j2c8)
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/optional/!=(_:_:)-9vqn3)
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/optional/!=(_:_:)-6y4t6)
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/optional/!=(_:_:)-9e46a)
- [~=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/optional/~=(_:_:))