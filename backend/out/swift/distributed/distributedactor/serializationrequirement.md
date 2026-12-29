
# SerializationRequirement

The serialization requirement to apply to all distributed declarations inside the actor.
```swift
associatedtype SerializationRequirement where Self.SerializationRequirement == Self.ActorSystem.SerializationRequirement
```