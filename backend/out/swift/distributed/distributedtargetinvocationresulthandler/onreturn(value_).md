
# onReturn(value:)

Invoked when the distributed target execution returns successfully. The `value` is the return value of the executed distributed invocation target.
```swift
func onReturn<Success>(value: Success) async throws
```

### Serialization Requirement

Implementations of this method must ensure that the `Success` type parameter conforms to the types’ `SerializationRequirement`.