
# InvocationDecoder

Type of [DistributedTargetInvocationDecoder](https://docs.swift.org/latest/documentation/distributed/distributedtargetinvocationdecoder) that should be used when decoding invocations during [executeDistributedTarget(on:target:invocationDecoder:handler:)](https://docs.swift.org/latest/documentation/distributed/distributedactorsystem/executedistributedtarget(on:target:invocationdecoder:handler:)) calls.
```swift
associatedtype InvocationDecoder : DistributedTargetInvocationDecoder where Self.InvocationDecoder.SerializationRequirement == Self.InvocationEncoder.SerializationRequirement
```