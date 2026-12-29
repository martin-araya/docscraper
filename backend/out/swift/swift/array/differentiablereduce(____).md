
# differentiableReduce(\_:\_:)

```swift
@differentiable(reverse, wrt: (self, initialResult)) func differentiableReduce<Result>(_ initialResult: Result, _ nextPartialResult: (Result, Element) -> Result) -> Result where Result : Differentiable
```

## Working with Array Differentiation

- [differentiableMap(\_:)](https://docs.swift.org/latest/documentation/swift/array/differentiablemap(_:))
- [Array.DifferentiableView](https://docs.swift.org/latest/documentation/swift/array/differentiableview)