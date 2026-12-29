
# InvocationEncoder

Type of [DistributedTargetInvocationEncoder](https://docs.swift.org/latest/documentation/distributed/distributedtargetinvocationencoder) that should be used when the Swift runtime needs to encode a distributed target call into an encoder, before passing it off to `remoteCall(...)`.
```swift
associatedtype InvocationEncoder : DistributedTargetInvocationEncoder where Self.InvocationEncoder.SerializationRequirement == Self.ResultHandler.SerializationRequirement
```