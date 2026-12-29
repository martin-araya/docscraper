
# flatMapError(\_:)

Returns a new result, mapping any failure value using the given transformation and unwrapping the produced result.
```swift
consuming func flatMapError<NewFailure>(_ transform: (Failure) -> Result<Success, NewFailure>) -> Result<Success, NewFailure> where NewFailure : Error
```

## Parameters

A closure that takes the failure value of the instance.
## Return Value

A `Result` instance, either from the closure or the previous `.success`.
## Transforming a Result

- [map(\_:)](https://docs.swift.org/latest/documentation/swift/result/map(_:))
- [mapError(\_:)](https://docs.swift.org/latest/documentation/swift/result/maperror(_:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/result/flatmap(_:))