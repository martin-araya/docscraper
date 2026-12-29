
# SerializationRequirement

The serialization requirement that will be applied to all distributed targets used with this system.
```swift
associatedtype SerializationRequirement where Self.SerializationRequirement == Self.InvocationDecoder.SerializationRequirement
```