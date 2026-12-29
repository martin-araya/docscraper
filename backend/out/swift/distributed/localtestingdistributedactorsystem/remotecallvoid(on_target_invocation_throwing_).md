
# remoteCallVoid(on:target:invocation:throwing:)

Inherited from `DistributedActorSystem.remoteCallVoid(on:target:invocation:throwing:)`.
```swift
func remoteCallVoid<Act, Err>(on actor: Act, target: RemoteCallTarget, invocation: inout InvocationEncoder, throwing errorType: Err.Type) async throws where Act : DistributedActor, Err : Error, Act.ID == LocalTestingActorID
```