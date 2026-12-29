
# DistributedTargetInvocationDecoder

Decoder that must be provided to `executeDistributedTarget` and is used by the Swift runtime to decode arguments of the invocation.
```swift
protocol DistributedTargetInvocationDecoder<SerializationRequirement>
```

### Decoding DistributedActor arguments using Codable

When using an actor system where `ActorID` is `Codable`, every distributed actor using that system is also implicitly `Codable` (see [DistributedActorSystem](https://docs.swift.org/latest/documentation/distributed/distributedactorsystem)). Such distributed actors are encoded as their `ActorID` stored in an `Encoder.singlevaluecontainer()`. When `Codable` is being used by such a system, the [decodeNextArgument()](https://docs.swift.org/latest/documentation/distributed/distributedtargetinvocationdecoder/decodenextargument()) method will be using `Decoder` to decode the incoming values, which may themselves be distributed actors.
An actor system must be provided to the `Decoder` in order for a distributed actor’s `Decodable.init(from:)` to be able to return the instance of the actor. Specifically, the decoded `ActorID` is passed to the actor system’s `resolve(id:as:)` method in order to return either a local instance identified by this ID, or creating a remote actor reference. Thus, you must set the actor system the decoding is performed for, on the decoder’s `userInfo`, as follows:
```swift
mutating func decodeNextArgument<Argument: SerializationRequirement>() throws -> Argument {
  let argumentData: Data = /// ...
  // ...
  decoder.userInfo[.actorSystemKey] = self.actorSystem
  return try Argument.decode(
}
```

## Conforming Types

[LocalTestingInvocationDecoder](https://docs.swift.org/latest/documentation/distributed/localtestinginvocationdecoder)
## Remote Calls

- [RemoteCallTarget](https://docs.swift.org/latest/documentation/distributed/remotecalltarget)
- [RemoteCallArgument](https://docs.swift.org/latest/documentation/distributed/remotecallargument)
- [DistributedTargetInvocationEncoder](https://docs.swift.org/latest/documentation/distributed/distributedtargetinvocationencoder)
- [DistributedTargetInvocationResultHandler](https://docs.swift.org/latest/documentation/distributed/distributedtargetinvocationresulthandler)