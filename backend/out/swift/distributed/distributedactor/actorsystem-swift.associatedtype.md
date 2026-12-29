
# ActorSystem

The type of transport used to communicate with actors of this type.
```swift
associatedtype ActorSystem : DistributedActorSystem where Self.ID == Self.ActorSystem.ActorID
```