
# recordReturnType(\_:)

Record the return type of the distributed method. This method will not be invoked if the target is returning `Void`.
```swift
mutating func recordReturnType<R>(_ type: R.Type) throws
```

### Serialization Requirement

Implementations of this method must ensure that the `R` type parameter conforms to the types’ `SerializationRequirement`.