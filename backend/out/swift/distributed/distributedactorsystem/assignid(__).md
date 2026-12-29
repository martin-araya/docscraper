
# assignID(\_:)

Assign an [ActorID](https://docs.swift.org/latest/documentation/distributed/distributedactorsystem/actorid) for the passed actor type.
```swift
func assignID<Act>(_ actorType: Act.Type) -> ActorID where Act : DistributedActor, Self.ActorID == Act.ID
```

## Discussion

This function is invoked by a distributed actor during its initialization, and the returned address value is stored along with it for the time of its lifetime.
The address MUST uniquely identify the actor, and allow resolving it. E.g. if an actor is created under address `addr1` then immediately invoking `` system.resolve(id: addr1, as: Greeter.self) `` MUST return a reference to the same actor.