
# flatMap(\_:)

Evaluates the given closure when this `Optional` instance is not `nil`, passing the unwrapped value as a parameter.
```swift
func flatMap<E, U>(_ transform: (Wrapped) throws(E) -> U?) throws(E) -> U? where E : Error, U : ~Copyable
```

## Parameters

A closure that takes the unwrapped value of the instance.
## Return Value

The result of the given closure. If this instance is `nil`, returns `nil`.
## Discussion

Use the `flatMap` method with a closure that returns an optional value. This example performs an arithmetic operation with an optional result on an optional integer.
```swift
let possibleNumber: Int? = Int("42")
let nonOverflowingSquare = possibleNumber.flatMap { x -> Int? in
    let (result, overflowed) = x.multipliedReportingOverflow(by: x)
    return overflowed ? nil : result
}
print(nonOverflowingSquare)
// Prints "Optional(1764)"
```

## Transforming an Optional Value

- [map(\_:)](https://docs.swift.org/latest/documentation/swift/optional/map(_:))