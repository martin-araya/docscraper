
# ResultHandler

The type of the result handler which will be offered the results returned by a distributed function invocation called via [executeDistributedTarget(on:target:invocationDecoder:handler:)](https://docs.swift.org/latest/documentation/distributed/distributedactorsystem/executedistributedtarget(on:target:invocationdecoder:handler:)).
```swift
associatedtype ResultHandler : DistributedTargetInvocationResultHandler
```