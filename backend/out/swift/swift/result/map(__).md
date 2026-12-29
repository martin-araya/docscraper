
# map(\_:)

Returns a new result, mapping any success value using the given transformation.
```swift
func map<NewSuccess>(_ transform: (Success) -> NewSuccess) -> Result<NewSuccess, Failure> where NewSuccess : ~Copyable
```

## Parameters

A closure that takes the success value of this instance.
## Return Value

A `Result` instance with the result of evaluating `transform` as the new success value if this instance represents a success.
## Discussion

Use this method when you need to transform the value of a `Result` instance when it represents a success. The following example transforms the integer success value of a result into a string:
```swift
func getNextInteger() -> Result<Int, Error> { /* ... */ }

let integerResult = getNextInteger()
// integerResult == .success(5)
let stringResult = integerResult.map { String($0) }
// stringResult == .success("5")
```

## Transforming a Result

- [mapError(\_:)](https://docs.swift.org/latest/documentation/swift/result/maperror(_:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/result/flatmap(_:))
- [flatMapError(\_:)](https://docs.swift.org/latest/documentation/swift/result/flatmaperror(_:))