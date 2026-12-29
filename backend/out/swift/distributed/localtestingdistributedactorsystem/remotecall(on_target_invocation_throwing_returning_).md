
# remoteCall(on:target:invocation:throwing:returning:)

Inherited from `DistributedActorSystem.remoteCall(on:target:invocation:throwing:returning:)`.
```swift
func remoteCall<Act, Err, Res>(on actor: Act, target: RemoteCallTarget, invocation: inout InvocationEncoder, throwing errorType: Err.Type, returning returnType: Res.Type) async throws -> Res where Act : DistributedActor, Err : Error, Res : Decodable, Res : Encodable, Act.ID == LocalTestingActorID
```