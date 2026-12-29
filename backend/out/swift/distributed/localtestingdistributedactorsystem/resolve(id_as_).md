
# resolve(id:as:)

Inherited from `DistributedActorSystem.resolve(id:as:)`.
```swift
func resolve<Act>(id: ActorID, as actorType: Act.Type) throws -> Act? where Act : DistributedActor
```