
# differentiableMap(\_:)

```swift
@differentiable(reverse, wrt: self) func differentiableMap<Result>(_ body: (Element) -> Result) -> [Result] where Result : Differentiable
```

## Working with Array Differentiation

- [differentiableReduce(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/differentiablereduce(_:_:))
- [Array.DifferentiableView](https://docs.swift.org/latest/documentation/swift/array/differentiableview)