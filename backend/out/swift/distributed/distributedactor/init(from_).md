
# init(from:)

Initializes an instance of this distributed actor by decoding its [id](https://docs.swift.org/latest/documentation/distributed/distributedactor/id), and passing it to the `DistributedActorSystem` obtained from `decoder.userInfo[actorSystemKey]`.
```swift
nonisolated init(from decoder: Decoder) throws
```

## Parameters

Used to decode the [id](https://docs.swift.org/latest/documentation/distributed/distributedactor/id) of this distributed actor.
## Requires: The decoder must have the \`CodingUserInfoKey.actorSystemKey\` set to

the [ActorSystem](https://docs.swift.org/latest/documentation/distributed/distributedactor/actorsystem-swift.associatedtype) that this actor expects, as it will be used to call [resolve(id:using:)](https://docs.swift.org/latest/documentation/distributed/distributedactor/resolve(id:using:)) on, in order to obtain the instance this initializer should return.
If the actor system value in `decoder.userInfo` is missing or mistyped; the `ID` fails to decode from the passed `decoder`;