
# random(using:)

Returns a vector mask with `true` or `false` randomly assigned in each lane, using the given generator as a source for randomness.
```swift
static func random<T>(using generator: inout T) -> SIMDMask where T : RandomNumberGenerator
```