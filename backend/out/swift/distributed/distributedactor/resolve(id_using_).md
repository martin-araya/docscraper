
# resolve(id:using:)

Resolves the passed in `id` against the `system`, returning either a local or remote actor reference.
```swift
static func resolve(id: ID, using system: ActorSystem) throws -> Self
```

## Parameters

Identity uniquely identifying a, potentially remote, actor in the system
`system` which should be used to resolve the `identity`, and be associated with the returned actor
## Discussion

The system will be asked to `resolve` the identity and return either a local instance or request a proxy to be created for this identity.
A remote distributed actor reference will forward all invocations through the system, allowing it to take over the remote messaging with the remote actor instance.
Upon successful return, the returned actor’s [id](https://docs.swift.org/latest/documentation/distributed/distributedactor/id) and [actorSystem](https://docs.swift.org/latest/documentation/distributed/distributedactor/actorsystem-swift.property) properties will be equal to the values passed as parameters to this method.