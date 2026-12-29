
# DistributedTargetInvocationResultHandler

Protocol a distributed invocation execution’s result handler.
```swift
protocol DistributedTargetInvocationResultHandler<SerializationRequirement>
```

## Overview

An instance conforming to this type must be passed when invoking [executeDistributedTarget(on:target:invocationDecoder:handler:)](https://docs.swift.org/latest/documentation/distributed/distributedactorsystem/executedistributedtarget(on:target:invocationdecoder:handler:)) while handling an incoming distributed call.
The handler will then be invoked with the return value (or error) that the invoked target returned (or threw).
## Conforming Types

[LocalTestingInvocationResultHandler](https://docs.swift.org/latest/documentation/distributed/localtestinginvocationresulthandler)
## Remote Calls

- [RemoteCallTarget](https://docs.swift.org/latest/documentation/distributed/remotecalltarget)
- [RemoteCallArgument](https://docs.swift.org/latest/documentation/distributed/remotecallargument)
- [DistributedTargetInvocationEncoder](https://docs.swift.org/latest/documentation/distributed/distributedtargetinvocationencoder)
- [DistributedTargetInvocationDecoder](https://docs.swift.org/latest/documentation/distributed/distributedtargetinvocationdecoder)