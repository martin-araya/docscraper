
# Resolvable()

Enables the attached to protocol to be resolved as remote distributed actor reference.
```swift
@attached(peer, names: prefixed(`$`)) @attached(extension, names: arbitrary) macro Resolvable()
```

### Requirements

The attached to type must be a protocol that refines the `DistributedActor` protocol. It must either specify a concrete `ActorSystem` or constrain it in such way that the system’s `SerializationRequirement` is statically known.
## Distributed Actors

- [DistributedActor](https://docs.swift.org/latest/documentation/distributed/distributedactor)
- [DistributedActorSystem](https://docs.swift.org/latest/documentation/distributed/distributedactorsystem)
- [buildDefaultDistributedRemoteActorExecutor(\_:)](https://docs.swift.org/latest/documentation/distributed/builddefaultdistributedremoteactorexecutor(_:))